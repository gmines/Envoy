"""
MSAL login / logout and callback views.
"""

import msal
from django.conf import settings
from django.contrib.auth import login
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.views import View
from django.views.generic import RedirectView

from .backends import MSALBackend


def _build_msal_app():
    return msal.ConfidentialClientApplication(
        settings.AZURE_CLIENT_ID,
        authority=f"{settings.AZURE_AUTHORITY.rstrip('/')}/{settings.AZURE_TENANT_ID}",
        client_credential=settings.AZURE_CLIENT_SECRET,
    )


class MSALLoginView(RedirectView):
    """Redirect to Azure Entra ID login."""

    permanent = False

    def get_redirect_url(self, *args, **kwargs):
        app = _build_msal_app()
        redirect_uri = settings.AZURE_REDIRECT_URI
        auth_url = app.get_authorization_request_url(
            scopes=settings.AZURE_SCOPES,
            redirect_uri=redirect_uri,
            state=self.request.build_absolute_uri(reverse("onboarding:home")) if hasattr(self.request, "build_absolute_uri") else "/",
        )
        return auth_url


class MSALCallbackView(View):
    """Handle OAuth callback from Azure."""

    def get(self, request):
        code = request.GET.get("code")
        if not code:
            return HttpResponseRedirect(settings.LOGIN_URL)

        app = _build_msal_app()
        result = app.acquire_token_by_authorization_code(
            code,
            scopes=settings.AZURE_SCOPES,
            redirect_uri=settings.AZURE_REDIRECT_URI,
        )

        if "id_token_claims" in result:
            user = MSALBackend().authenticate(request, token_claims=result["id_token_claims"])
            if user:
                login(request, user, backend="auth_msal.backends.MSALBackend")
                next_url = request.GET.get("state", settings.LOGIN_REDIRECT_URL)
                return HttpResponseRedirect(next_url)

        return HttpResponseRedirect(settings.LOGIN_URL)


class MSALLogoutView(RedirectView):
    """Log out and redirect to Azure logout or home."""

    permanent = False

    def get_redirect_url(self, *args, **kwargs):
        from django.contrib.auth import logout
        logout(self.request)
        post_logout = f"https://login.microsoftonline.com/{settings.AZURE_TENANT_ID}/oauth2/v2.0/logout"
        return post_logout + "?post_logout_redirect_uri=" + self.request.build_absolute_uri("/")
