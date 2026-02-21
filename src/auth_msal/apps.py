from django.apps import AppConfig


class AuthMsalConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "auth_msal"
    verbose_name = "Azure Entra ID Auth"
