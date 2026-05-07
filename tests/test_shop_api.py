from decimal import Decimal

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.cart.models import CartItem
from apps.orders.models import Order
from apps.products.models import Product


User = get_user_model()


class ShopApiTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="buyer",
            email="buyer@example.com",
            password="strongpass123",
            balance=Decimal("1000.00"),
        )
        response = self.client.post(
            reverse("login"),
            {"username": "buyer", "password": "strongpass123"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {response.data['access']}")
        self.product = Product.objects.create(
            name="Laptop",
            description="Work machine",
            price=Decimal("500.00"),
            stock=5,
        )

    def test_user_can_add_product_to_cart(self):
        response = self.client.post(
            reverse("cart-item-create"),
            {"product_id": self.product.id, "quantity": 2},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(CartItem.objects.count(), 1)
        self.assertEqual(CartItem.objects.first().quantity, 2)

    def test_user_can_create_order_from_cart(self):
        self.client.post(
            reverse("cart-item-create"),
            {"product_id": self.product.id, "quantity": 2},
            format="json",
        )

        response = self.client.post(reverse("order-create"), format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.user.refresh_from_db()
        self.product.refresh_from_db()
        self.assertEqual(Order.objects.count(), 1)
        self.assertEqual(self.user.balance, Decimal("0.00"))
        self.assertEqual(self.product.stock, 3)
        self.assertEqual(CartItem.objects.count(), 0)

    def test_order_creation_fails_when_balance_is_too_low(self):
        self.user.balance = Decimal("100.00")
        self.user.save(update_fields=["balance"])
        self.client.post(
            reverse("cart-item-create"),
            {"product_id": self.product.id, "quantity": 1},
            format="json",
        )

        response = self.client.post(reverse("order-create"), format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data["detail"], "Not enough balance.")
        self.assertEqual(Order.objects.count(), 0)

    def test_order_creation_fails_when_stock_is_too_low(self):
        self.client.post(
            reverse("cart-item-create"),
            {"product_id": self.product.id, "quantity": 10},
            format="json",
        )

        response = self.client.post(reverse("order-create"), format="json")

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Not enough stock", response.data["detail"])
        self.assertEqual(Order.objects.count(), 0)

    def test_user_can_deposit_money(self):
        response = self.client.post(
            reverse("deposit"),
            {"amount": "250.00"},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.user.refresh_from_db()
        self.assertEqual(self.user.balance, Decimal("1250.00"))
