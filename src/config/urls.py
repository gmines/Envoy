"""
URL configuration for New Client Onboarding.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("onboarding.urls")),
    path("auth/", include("auth_msal.urls")),
]
