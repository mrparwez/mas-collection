from django.db.models import Count, Q
from rest_framework import generics, status
from drf_spectacular.types import OpenApiTypes
from drf_spectacular.utils import OpenApiParameter, extend_schema
from rest_framework.response import Response

from .models import Category, Product
from .serializers import CategorySerializer, ProductSerializer


class CategoryListAPIView(generics.ListCreateAPIView):
    serializer_class = CategorySerializer

    def get_queryset(self):
        return Category.objects.filter(is_active=True).annotate(
            product_count=Count("products", filter=Q(products__is_available=True))
        )


class ProductListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = ProductSerializer
    
    @extend_schema(
        parameters=[
            OpenApiParameter("category", OpenApiTypes.INT, description="Filter by category ID"),
            OpenApiParameter("category_slug", OpenApiTypes.STR, description="Filter by category slug"),
            OpenApiParameter("q", OpenApiTypes.STR, description="Search by name, SKU, or description"),
            OpenApiParameter("min_price", OpenApiTypes.NUMBER, description="Minimum price"),
            OpenApiParameter("max_price", OpenApiTypes.NUMBER, description="Maximum price"),
        ]
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def get_queryset(self):
        queryset = Product.objects.select_related("category").filter(is_available=True)

        category_id = self.request.query_params.get("category")
        category_slug = self.request.query_params.get("category_slug")
        search = self.request.query_params.get("q")
        min_price = self.request.query_params.get("min_price")
        max_price = self.request.query_params.get("max_price")

        if category_id:
            queryset = queryset.filter(category_id=category_id)
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        if search:
            queryset = queryset.filter(
                Q(name__icontains=search)
                | Q(sku__icontains=search)
                | Q(description__icontains=search)
            )
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        return queryset


class ProductRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = ProductSerializer
    queryset = Product.objects.select_related("category").all()

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        # Soft delete / mark unavailable instead of losing order history references
        instance.is_available = False
        instance.save(update_fields=["is_available", "updated_at"])
        return Response(
            {"detail": "Product marked as unavailable."},
            status=status.HTTP_200_OK,
        )