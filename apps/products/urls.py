from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoryViewSet, ProductViewSet, ReviewViewSet

router = DefaultRouter()
router.register(r"categories", CategoryViewSet, basename="category")
router.register(r"", ProductViewSet, basename="product")

urlpatterns = [
    path("", include(router.urls)),
    path("<slug:product_slug>/reviews/", ReviewViewSet.as_view({
        "get": "list",
        "post": "create"
    }), name="product-reviews"),
    path("<slug:product_slug>/reviews/<int:pk>/", ReviewViewSet.as_view({
        "get": "retrieve",
        "put": "update",
        "patch": "partial_update",
        "delete": "destroy"
    }), name="product-review-detail"),
]
