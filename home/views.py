from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, render

from .models import Category, Product


class IndexPage:
    def index(request):
        featured_products = Product.objects.select_related("category").filter(
            is_available=True
        )[:8]
        return render(request, "index.html", {"featured_products": featured_products})


class AboutUsPage:
    def about(request):
        return render(request, "about.html")


class ProductsPage:
    def products(request):
        category_slug = request.GET.get("category", "").strip()
        search_query = request.GET.get("q", "").strip()

        categories = Category.objects.filter(is_active=True).annotate(
            product_count=Count("products", filter=Q(products__is_available=True))
        )

        products = Product.objects.select_related("category").filter(is_available=True)

        active_category = None
        if category_slug:
            active_category = get_object_or_404(
                Category, slug=category_slug, is_active=True
            )
            products = products.filter(category=active_category)

        if search_query:
            products = products.filter(
                Q(name__icontains=search_query)
                | Q(sku__icontains=search_query)
                | Q(description__icontains=search_query)
            )

        context = {
            "categories": categories,
            "products": products,
            "active_category": active_category,
            "search_query": search_query,
        }
        return render(request, "products.html", context)


class ProductDetailsPage:
    def product_detail(request, pk=None):
        queryset = Product.objects.select_related("category").filter(is_available=True)
        if pk is not None:
            product = get_object_or_404(queryset, pk=pk)
        else:
            product = queryset.first()

        related_products = []
        if product:
            related_products = list(
                queryset.filter(category=product.category).exclude(pk=product.pk)[:4]
            )

        context = {
            "product": product,
            "related_products": related_products,
        }
        return render(request, "product_detail.html", context)


class ContactPage:
    def contact(request):
        return render(request, "contact.html")


class CartPage:
    def cart(request):
        return render(request, "cart.html")


class CheckoutPage:
    def checkout(request):
        return render(request, "checkout.html")


class RegisterPage:
    def register(request):
        return render(request, "register.html")