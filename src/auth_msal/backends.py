"""
MSAL / Azure Entra ID authentication backend.
"""

from django.contrib.auth.backends import BaseBackend
from django.contrib.auth.base_user import BaseUserManager

from .models import EntraUser


class MSALBackend(BaseBackend):
    """
    Authenticates users from Azure Entra ID token claims.
    Creates or updates EntraUser based on token data.
    """

    def authenticate(self, request, token_claims=None, **kwargs):
        if not token_claims:
            return None

        oid = token_claims.get("oid") or token_claims.get("sub")
        if not oid:
            return None

        email = token_claims.get("email") or token_claims.get("preferred_username") or token_claims.get("upn")
        name = token_claims.get("name", "")

        user, _ = EntraUser.objects.update_or_create(
            oid=oid,
            defaults={
                "email": email or "",
                "display_name": name,
            },
        )
        return user

    def get_user(self, user_id):
        try:
            return EntraUser.objects.get(pk=user_id)
        except EntraUser.DoesNotExist:
            return None
