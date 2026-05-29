from rest_framework import viewsets, permissions, mixins, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.shortcuts import get_object_or_404
from rest_framework.exceptions import PermissionDenied, ValidationError

from .models import Cart, CartItem, Order
from .serializers import CartSerializer, CartItemSerializer, OrderSerializer
from apps.products.models import Product


class CartViewSet(viewsets.GenericViewSet, mixins.ListModelMixin):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = CartSerializer

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

    def list(self, request, *args, **kwargs):
        cart, created = Cart.objects.get_or_create(user=request.user)
        serializer = self.get_serializer(cart)
        return Response(serializer.data)

    @action(detail=False, methods=["post"], url_path="add-item")
    def add_item(self, request):
        cart, _ = Cart.objects.get_or_create(user=request.user)
        product_id = request.data.get("product_id")
        quantity = int(request.data.get("quantity", 1))

        if quantity <= 0:
            raise ValidationError("Quantity must be greater than zero.")

        product = get_object_or_404(Product, id=product_id)
        if product.stock < quantity:
            raise ValidationError(f"Not enough stock. Only {product.stock} available.")

        cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not created:
            if product.stock < cart_item.quantity + quantity:
                 raise ValidationError("Not enough stock to add more to cart.")
            cart_item.quantity += quantity
        else:
            cart_item.quantity = quantity
        cart_item.save()

        return Response(CartSerializer(cart).data, status=status.HTTP_200_OK)

    @action(detail=False, methods=["post"], url_path="remove-item")
    def remove_item(self, request):
        cart = get_object_or_404(Cart, user=request.user)
        item_id = request.data.get("item_id")
        cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
        cart_item.delete()
        return Response(CartSerializer(cart).data, status=status.HTTP_200_OK)


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        if self.request.user.is_admin_user:
            return Order.objects.all()
        return Order.objects.filter(user=self.request.user)

    def perform_destroy(self, instance):
        if instance.status != Order.Status.PENDING:
            raise ValidationError("Cannot delete an order that is not pending.")
        if instance.user != self.request.user and not self.request.user.is_admin_user:
            raise PermissionDenied("You can only delete your own orders.")
        instance.delete()

    @action(detail=True, methods=["patch"], url_path="update-status", permission_classes=[permissions.IsAdminUser])
    def update_status(self, request, pk=None):
        order = self.get_object()
        new_status = request.data.get("status")
        if new_status not in [choice[0] for choice in Order.Status.choices]:
             raise ValidationError("Invalid status.")
        order.status = new_status
        order.save()
        return Response(self.get_serializer(order).data)
