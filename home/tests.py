# from decimal import Decimal

# from django.test import TestCase
# from django.urls import reverse
# from rest_framework import status
# from rest_framework.test import APITestCase

# from .models import Cart, CartItem, Category, Order, OrderItem, Product

# class SignalTests(TestCase):
#     def setUp(self):
#         self.category = Category.objects.create(name="Silk Wear", is_active=True)
#         self.product = Product.objects.create(
#             category=self.category,
#             name="Kanjeevaram Saree",
#             sku="MAS-401",
#             price=Decimal("3999.00"),
#             stock=5,
#             is_available=True,
#         )

#     def test_order_item_decrements_product_stock_and_marks_unavailable(self):
#         order = Order.objects.create(
#             full_name="Riya Verma",
#             email="riya@example.com",
#             shipping_address="Bhiwandi, Maharashtra",
#             total_amount=Decimal("19995.00"),
#         )
#         OrderItem.objects.create(
#             order=order,
#             product=self.product,
#             unit_price=self.product.price,
#             quantity=5,
#         )

#         self.product.refresh_from_db()
#         self.assertEqual(self.product.stock, 0)
#         self.assertFalse(self.product.is_available)
        
# class EcommerceModelTests(TestCase):
#     def setUp(self):
#         self.category = Category.objects.create(name="Ethnic Wear", is_active=True)
#         self.product = Product.objects.create(
#             category=self.category,
#             name="Bandhani Silk Saree",
#             sku="MAS-101",
#             description="Festive hand-dyed saree",
#             price=Decimal("2499.00"),
#             stock=8,
#             is_available=True,
#         )

#     def test_category_slug_and_str(self):
#         self.assertEqual(self.category.slug, "ethnic-wear")
#         self.assertEqual(str(self.category), "Ethnic Wear")

#     def test_product_in_stock_property(self):
#         self.assertTrue(self.product.in_stock)
#         self.product.stock = 0
#         self.product.save()
#         self.assertFalse(self.product.in_stock)

#     def test_cart_item_and_order_item_line_total(self):
#         cart = Cart.objects.create(session_key="test-session-1")
#         cart_item = CartItem.objects.create(cart=cart, product=self.product, quantity=2)
#         self.assertEqual(cart_item.line_total, Decimal("4998.00"))

#         order = Order.objects.create(
#             full_name="Aarav Sharma",
#             email="aarav@example.com",
#             shipping_address="Powai, Mumbai",
#             total_amount=Decimal("4998.00"),
#         )
#         order_item = OrderItem.objects.create(
#             order=order,
#             product=self.product,
#             unit_price=self.product.price,
#             quantity=2,
#         )
#         self.assertEqual(order_item.line_total, Decimal("4998.00"))


# class StorefrontViewTests(TestCase):
#     def setUp(self):
#         self.cat_women = Category.objects.create(name="Women", is_active=True)
#         self.cat_men = Category.objects.create(name="Men", is_active=True)
#         self.p1 = Product.objects.create(
#             category=self.cat_women,
#             name="Designer Anarkali",
#             sku="MAS-201",
#             price=Decimal("1899.00"),
#             stock=5,
#             is_available=True,
#         )
#         self.p2 = Product.objects.create(
#             category=self.cat_men,
#             name="Linen Kurta",
#             sku="MAS-202",
#             price=Decimal("1299.00"),
#             stock=10,
#             is_available=True,
#         )

#     def test_products_page_filter_and_search(self):
#         url = reverse("products")
#         response = self.client.get(url, {"category": self.cat_women.slug, "q": "Anarkali"})
#         self.assertEqual(response.status_code, 200)
#         self.assertContains(response, "Designer Anarkali")
#         self.assertNotContains(response, "Linen Kurta")

#     def test_product_detail_page_200_and_404(self):
#         ok_response = self.client.get(reverse("product_detail", kwargs={"pk": self.p1.pk}))
#         self.assertEqual(ok_response.status_code, 200)
#         self.assertContains(ok_response, "Designer Anarkali")

#         missing_response = self.client.get(reverse("product_detail", kwargs={"pk": 9999}))
#         self.assertEqual(missing_response.status_code, 404)


# class ProductAPITests(APITestCase):
#     def setUp(self):
#         self.category = Category.objects.create(name="Festive", is_active=True)
#         self.product = Product.objects.create(
#             category=self.category,
#             name="Embroidered Lehenga",
#             sku="MAS-301",
#             price=Decimal("4999.00"),
#             stock=4,
#             is_available=True,
#         )

#     def test_list_products_and_search(self):
#         url = reverse("api-products")
#         response = self.client.get(url, {"q": "Lehenga"})
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.assertEqual(response.data["count"], 1)
#         self.assertEqual(response.data["results"][0]["sku"], "MAS-301")

#     def test_create_product_via_api(self):
#         url = reverse("api-products")
#         payload = {
#             "category": self.category.id,
#             "name": "Velvet Shawl",
#             "sku": "MAS-302",
#             "description": "Winter shawl",
#             "price": "1599.00",
#             "stock": 12,
#             "is_available": True,
#         }
#         response = self.client.post(url, payload, format="json")
#         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
#         self.assertTrue(Product.objects.filter(sku="MAS-302").exists())

#     def test_delete_product_soft_marks_unavailable(self):
#         url = reverse("api-product-detail", kwargs={"pk": self.product.pk})
#         response = self.client.delete(url)
#         self.assertEqual(response.status_code, status.HTTP_200_OK)
#         self.product.refresh_from_db()
#         self.assertFalse(self.product.is_available)