from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import EntraUser


@admin.register(EntraUser)
class EntraUserAdmin(BaseUserAdmin):
    list_display = ["oid", "email", "display_name", "is_active", "is_staff"]
    list_filter = ["is_active", "is_staff"]
    search_fields = ["oid", "email", "display_name"]
    ordering = ["email"]
    fieldsets = (
        (None, {"fields": ("oid", "email", "display_name")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
    )
    add_fieldsets = (
        (None, {"fields": ("oid", "email", "display_name")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser")}),
    )
