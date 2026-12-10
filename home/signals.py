from django.db.models import F
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from django.utils.text import slugify

from .models import Category, OrderItem, Product


@receiver(pre_save, sender=Category)
def ensure_category_slug(sender, instance, **kwargs):
    if instance.slug:
        return

    base_slug = slugify(instance.name) or "category"
    slug = base_slug
    counter = 1
    qs = Category.objects.exclude(pk=instance.pk)
    while qs.filter(slug=slug).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1
    instance.slug = slug


@receiver(post_save, sender=Product)
def sync_product_availability_on_zero_stock(sender, instance, created, update_fields, **kwargs):
    # Prevent recursive loop when saving availability/stock
    if update_fields and set(update_fields).issubset({"is_available", "stock"}):
        pass

    if instance.stock <= 0 and instance.is_available:
        Product.objects.filter(pk=instance.pk).update(is_available=False)


@receiver(post_save, sender=OrderItem)
def decrement_product_stock_on_order_item(sender, instance, created, **kwargs):
    if not created:
        return

    Product.objects.filter(pk=instance.product_id).update(
        stock=F("stock") - instance.quantity
    )
    instance.product.refresh_from_db(fields=["stock", "is_available"])
    if instance.product.stock <= 0 and instance.product.is_available:
        Product.objects.filter(pk=instance.product_id).update(is_available=False)