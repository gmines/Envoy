"""Tests for audit and onboarding models."""

import pytest
from audit.models import AuditLog
from onboarding.models import OnboardingSubmission, Signatory


@pytest.mark.django_db
def test_audit_log_create():
    AuditLog.objects.create(
        user_id="user-1",
        user_email="user@example.com",
        action="create",
        resource_type="onboarding",
    )
    assert AuditLog.objects.count() == 1


@pytest.mark.django_db
def test_onboarding_submission_create(user):
    s = OnboardingSubmission.objects.create(
        submitted_by=user,
        client_email="client@example.com",
        status="draft",
        form_data={"company_name": "Acme"},
    )
    assert s.pk
    assert s.client_email == "client@example.com"


@pytest.mark.django_db
def test_signatory_create():
    sig = Signatory.objects.create(email="signatory@example.com", order=1)
    assert sig.email == "signatory@example.com"
