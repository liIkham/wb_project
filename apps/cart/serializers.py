from decimal import Decimal

from rest_framework import serializers

from apps.products.models import Product
from apps.products.serializers import ProductSerializer

from .models import Cart, CartItem


class CartItemWriteSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)

    def validate_product_id(self, value):
        if not Product.objects.filter(pk=value).exists():
            raise serializers.ValidationError("Product does not exist.")
        return value


class CartItemUpdateSerializer(serializers.Serializer):
    quantity = serializers.IntegerField(min_value=1)


class CartItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = CartItem
        fields = ("id", "product", "quantity", "total_price", "created_at", "updated_at")

    def get_total_price(self, obj):
        return str(obj.product.price * obj.quantity)


class CartSerializer(serializers.ModelSerializer):
    items = serializers.SerializerMethodField()
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields = ("id", "user", "items", "total_price", "created_at", "updated_at")
        read_only_fields = fields

    def get_items(self, obj):
        items = obj.items.select_related("product")
        return CartItemSerializer(items, many=True).data

    def get_total_price(self, obj):
        total = sum(
            (item.product.price * item.quantity for item in obj.items.select_related("product")),
            start=Decimal("0.00"),
        )
        return str(total)
