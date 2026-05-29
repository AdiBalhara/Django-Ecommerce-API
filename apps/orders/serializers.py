from rest_framework import serializers
from .models import Cart, CartItem, Order, OrderItem
from apps.products.serializers import ProductSerializer


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    product_id = serializers.IntegerField(write_only=True)
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = CartItem
        fields = ("id", "product", "product_id", "quantity", "total_price")
        read_only_fields = ("id", "total_price")


class CartSerializer(serializers.ModelSerializer):
    items = CartItemSerializer(many=True, read_only=True)
    total_amount = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ("id", "user", "items", "total_amount", "created_at", "updated_at")
        read_only_fields = ("id", "user", "created_at", "updated_at")

    def get_total_amount(self, obj):
        return sum(item.total_price for item in obj.items.all())


class OrderItemSerializer(serializers.ModelSerializer):
    total_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)

    class Meta:
        model = OrderItem
        fields = ("id", "product", "product_name", "price", "quantity", "total_price")
        read_only_fields = ("id", "product_name", "price", "total_price")


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = (
            "id", "user", "status", "total_amount", "shipping_address",
            "tracking_number", "items", "created_at", "updated_at"
        )
        read_only_fields = ("id", "user", "status", "total_amount", "tracking_number", "created_at", "updated_at")

    def create(self, validated_data):
        user = self.context["request"].user
        cart = getattr(user, 'cart', None)
        
        if not cart or not cart.items.exists():
            raise serializers.ValidationError({"detail": "Cart is empty"})

        total_amount = sum(item.total_price for item in cart.items.all())
        order = Order.objects.create(user=user, total_amount=total_amount, **validated_data)

        for cart_item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                product_name=cart_item.product.name,
                price=cart_item.product.price,
                quantity=cart_item.quantity
            )
            # Signal will handle stock decrement
            
        cart.items.all().delete()
        return order
