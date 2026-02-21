"""Pytest configuration and fixtures."""

import pytest
from django.contrib.auth import get_user_model


@pytest.fixture
def user(db):
    User = get_user_model()
    return User.objects.create_user(oid="test-oid-123", email="test@example.com")
