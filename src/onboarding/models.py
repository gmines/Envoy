"""
Onboarding models: client form data, PDF generation, signatories, Adobe Sign.
"""

from django.conf import settings
from django.db import models
from django.utils import timezone


class Signatory(models.Model):
    """Default signatories for Adobe Sign workflow, manageable in admin."""

    email = models.EmailField()
    display_name = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "email"]
        verbose_name_plural = "Signatories"

    def __str__(self):
        return self.display_name or self.email


class OnboardingSubmission(models.Model):
    """Client onboarding form submission and PDF lifecycle."""

    STATUS_CHOICES = [
        ("draft", "Draft"),
        ("submitted", "Submitted"),
        ("generating", "Generating PDF"),
        ("sent", "Sent for Signature"),
        ("signed", "Signed"),
        ("failed", "Failed"),
    ]

    submitted_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="onboarding_submissions",
    )
    client_email = models.EmailField(help_text="Main signatory - client's email")
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default="draft", db_index=True)
    form_data = models.JSONField(default=dict)
    pdf_path = models.CharField(max_length=512, blank=True, db_index=True)
    adobe_agreement_id = models.CharField(max_length=255, blank=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Onboarding #{self.pk} - {self.client_email} ({self.status})"


class OnboardingSignatory(models.Model):
    """Signatory override for a specific submission."""

    submission = models.ForeignKey(
        OnboardingSubmission,
        on_delete=models.CASCADE,
        related_name="signatories",
    )
    email = models.EmailField()
    display_name = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
