"""
Django Admin for onboarding: submissions, signatories, Celery task rerun.
"""

from django.contrib import admin

from . import celery_admin  # noqa: F401 - registers TaskResult admin with rerun action

from . import celery_admin  # Registers TaskResult admin
from django.utils.html import format_html

from .models import OnboardingSignatory, OnboardingSubmission, Signatory


class OnboardingSignatoryInline(admin.TabularInline):
    model = OnboardingSignatory
    extra = 0


@admin.register(OnboardingSubmission)
class OnboardingSubmissionAdmin(admin.ModelAdmin):
    list_display = ["id", "client_email", "status", "submitted_by", "created_at", "pdf_link"]
    list_filter = ["status", "created_at"]
    search_fields = ["client_email", "form_data", "adobe_agreement_id"]
    readonly_fields = ["created_at", "updated_at", "pdf_path", "adobe_agreement_id"]
    inlines = [OnboardingSignatoryInline]
    date_hierarchy = "created_at"

    def pdf_link(self, obj):
        if obj.pdf_path:
            return format_html('<a href="/pdf/{}/view/">View</a>', obj.pk)
        return "—"
    pdf_link.short_description = "PDF"


@admin.register(Signatory)
class SignatoryAdmin(admin.ModelAdmin):
    list_display = ["email", "display_name", "order", "is_active"]
    list_editable = ["order", "is_active"]
    list_filter = ["is_active"]
    search_fields = ["email", "display_name"]
