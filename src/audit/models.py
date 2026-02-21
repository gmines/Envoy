"""
Audit trail models for tracking all user actions.
"""

from django.conf import settings
from django.db import models


class AuditLog(models.Model):
    """Records every user action for compliance and debugging."""

    ACTION_CHOICES = [
        ("create", "Create"),
        ("read", "Read"),
        ("update", "Update"),
        ("delete", "Delete"),
        ("login", "Login"),
        ("logout", "Logout"),
        ("submit", "Submit"),
        ("sign", "Sign"),
    ]

    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
    user_id = models.CharField(max_length=255, blank=True, db_index=True)
    user_email = models.EmailField(blank=True, db_index=True)
    action = models.CharField(max_length=32, choices=ACTION_CHOICES, db_index=True)
    resource_type = models.CharField(max_length=128, blank=True, db_index=True)
    resource_id = models.CharField(max_length=255, blank=True, db_index=True)
    details = models.JSONField(default=dict, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    request_path = models.CharField(max_length=512, blank=True)
    request_method = models.CharField(max_length=10, blank=True)

    class Meta:
        ordering = ["-timestamp"]
        verbose_name = "Audit Log"
        verbose_name_plural = "Audit Logs"
        indexes = [
            models.Index(fields=["user_id", "timestamp"]),
            models.Index(fields=["resource_type", "resource_id"]),
            models.Index(fields=["action", "timestamp"]),
        ]

    def __str__(self):
        return f"{self.action} by {self.user_email or self.user_id or 'anonymous'} at {self.timestamp}"
