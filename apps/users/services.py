from decimal import Decimal

from django.contrib.auth import get_user_model
from django.db import transaction


User = get_user_model()


@transaction.atomic
def deposit_to_balance(user: User, amount: Decimal) -> User:
    locked_user = User.objects.select_for_update().get(pk=user.pk)
    locked_user.balance += amount
    locked_user.save(update_fields=["balance"])
    return locked_user
