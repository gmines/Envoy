"""
Django Admin for Audit Log - searchable audit trail.
"""

from django.contrib import admin
from django.utils.html import format_html
from .models import AuditLog


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ["timestamp", "user_display", "action", "resource_type", "request_path", "ip_display"]
    list_filter = ["action", "resource_type", "timestamp"]
    search_fields = ["user_id", "user_email", "resource_type", "resource_id", "request_path", "details"]
    readonly_fields = [
        "timestamp", "user_id", "user_email", "action", "resource_type", "resource_id",
        "details", "ip_address", "user_agent", "request_path", "request_method",
    ]
    date_hierarchy = "timestamp"
    ordering = ["-timestamp"]
    list_per_page = 50

    def user_display(self, obj):
        return obj.user_email or obj.user_id or "—"
    user_display.short_description = "User"

    def ip_display(self, obj):
        return obj.ip_address or "—"
    ip_display.short_description = "IP"

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
