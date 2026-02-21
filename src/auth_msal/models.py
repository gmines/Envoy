"""
User model for Azure Entra ID authenticated users.
"""

from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.db import models


class EntraUserManager(BaseUserManager):
    def create_user(self, oid, email="", **extra_fields):
        if not oid:
            raise ValueError("oid is required")
        user = self.model(oid=oid, email=email, **extra_fields)
        user.set_unusable_password()
        user.save(using=self._db)
        return user

    def create_superuser(self, oid, email="", **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        return self.create_user(oid, email=email, **extra_fields)


class EntraUser(AbstractBaseUser, PermissionsMixin):
    """
    User model for Entra ID. Uses oid (object id) as the primary identifier.
    Roles can be derived from OAuth scopes or group memberships.
    """

    oid = models.CharField(max_length=255, unique=True, db_index=True)
    email = models.EmailField(blank=True)
    display_name = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    date_joined = models.DateTimeField(auto_now_add=True)

    objects = EntraUserManager()

    USERNAME_FIELD = "oid"
    REQUIRED_FIELDS = ["email"]

    class Meta:
        verbose_name = "Entra User"
        verbose_name_plural = "Entra Users"

    def __str__(self):
        return self.email or self.display_name or self.oid

    def get_username(self):
        return self.oid
