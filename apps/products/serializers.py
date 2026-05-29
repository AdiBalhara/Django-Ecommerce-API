from rest_framework import serializers
from .models import Category, Product, Review
from apps.users.serializers import UserSerializer


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ("id", "name", "slug", "description", "image")


class ReviewSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Review
        fields = ("id", "user", "rating", "comment", "created_at")
        read_only_fields = ("id", "user", "created_at")

    def create(self, validated_data):
        user = self.context["request"].user
        product = self.context["product"]
        return Review.objects.create(user=user, product=product, **validated_data)


class ProductSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source="category", write_only=True
    )
    vendor = UserSerializer(read_only=True)
    average_rating = serializers.FloatField(read_only=True)
    reviews_count = serializers.IntegerField(source="reviews.count", read_only=True)

    class Meta:
        model = Product
        fields = (
            "id", "name", "slug", "description", "price", "stock", "image",
            "category", "category_id", "vendor", "is_active", "average_rating",
            "reviews_count", "created_at", "updated_at"
        )
        read_only_fields = ("id", "vendor", "average_rating", "created_at", "updated_at")

    def create(self, validated_data):
        user = self.context["request"].user
        return Product.objects.create(vendor=user, **validated_data)
