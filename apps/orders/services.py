import logging
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.db import transaction

from apps.cart.models import Cart, CartItem
from apps.products.models import Product

from .exceptions import EmptyCartError, InsufficientBalanceError, InsufficientStockError
from .models import Order, OrderItem


logger = logging.getLogger("orders")
User = get_user_model()


@transaction.atomic
def create_order_from_cart(user):
    locked_user = User.objects.select_for_update().get(pk=user.pk)
    cart = Cart.objects.select_for_update().filter(user=locked_user).first()
    if cart is None:
        raise EmptyCartError("Cart is empty.")

    cart_items = list(CartItem.objects.select_for_update().select_related("product").filter(cart=cart))
    if not cart_items:
        raise EmptyCartError("Cart is empty.")

    total_amount = Decimal("0.00")
    for item in cart_items:
        product = Product.objects.select_for_update().get(pk=item.product_id)
        if product.stock < item.quantity:
            raise InsufficientStockError(f"Not enough stock for product {product.name}.")
        total_amount += product.price * item.quantity

    if locked_user.balance < total_amount:
        raise InsufficientBalanceError("Not enough balance.")

    order = Order.objects.create(user=locked_user, total_amount=total_amount)
    order_items = []
    for item in cart_items:
        product = Product.objects.select_for_update().get(pk=item.product_id)
        product.stock -= item.quantity
        product.save(update_fields=["stock"])
        order_items.append(
            OrderItem(
                order=order,
                product=product,
                quantity=item.quantity,
                price=product.price,
            )
        )
    OrderItem.objects.bulk_create(order_items)

    locked_user.balance -= total_amount
    locked_user.save(update_fields=["balance"])

    CartItem.objects.filter(cart=cart).delete()

    logger.info("Order %s created for user %s with total %s", order.pk, locked_user.pk, total_amount)
    send_mail(
        subject="Order created",
        message=f"Order #{order.pk} was created successfully. Total: {total_amount}.",
        from_email="noreply@example.com",
        recipient_list=[locked_user.email],
        fail_silently=True,
    )
    return order
