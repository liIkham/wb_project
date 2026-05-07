from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Finance", {"fields": ("balance",)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Finance", {"fields": ("email", "balance")}),
    )
    list_display = ("id", "username", "email", "is_staff", "balance")
