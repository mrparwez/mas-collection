from django.urls import path
from . import views,api_views

urlpatterns = [
    path("index/", views.IndexPage.index, name="index"),
    path("about/", views.AboutUsPage.about, name="about"),
    path("products/", views.ProductsPage.products, name="products"),
    path("product_detail/", views.ProductDetailsPage.product_detail, name="product_detail_default"),
    path("product_detail/<int:pk>/", views.ProductDetailsPage.product_detail, name="product_detail"),
    path("contact/", views.ContactPage.contact, name="contact"),
    path("cart/", views.CartPage.cart, name="cart"),
    path("checkout/", views.CheckoutPage.checkout, name="checkout"),
    path("register/", views.RegisterPage.register, name="register"),
    
    # DRF REST API routes
    path("api/categories/", api_views.CategoryListAPIView.as_view(), name="api-categories"),
    path("api/products/", api_views.ProductListCreateAPIView.as_view(), name="api-products"),
    path(
        "api/products/<int:pk>/",
        api_views.ProductRetrieveUpdateDestroyAPIView.as_view(),
        name="api-product-detail",
    ),
]