from django.db import transaction
from django.shortcuts import get_object_or_404

from apps.products.models import Product

from .models import Cart, CartItem


def get_or_create_cart(user):
    return Cart.objects.get_or_create(user=user)[0]


@transaction.atomic
def add_product_to_cart(user, product_id: int, quantity: int) -> CartItem:
    cart = Cart.objects.select_for_update().get_or_create(user=user)[0]
    product = get_object_or_404(Product, pk=product_id)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product, defaults={"quantity": quantity})
    if not created:
        item.quantity += quantity
        item.save(update_fields=["quantity", "updated_at"])
    return item


@transaction.atomic
def change_cart_item_quantity(user, item_id: int, quantity: int) -> CartItem:
    cart = get_object_or_404(Cart.objects.select_for_update(), user=user)
    item = get_object_or_404(CartItem.objects.select_for_update(), pk=item_id, cart=cart)
    item.quantity = quantity
    item.save(update_fields=["quantity", "updated_at"])
    return item


@transaction.atomic
def remove_cart_item(user, item_id: int) -> None:
    cart = get_object_or_404(Cart.objects.select_for_update(), user=user)
    get_object_or_404(CartItem, pk=item_id, cart=cart).delete()
