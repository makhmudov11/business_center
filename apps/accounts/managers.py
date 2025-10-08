from django.contrib.auth.models import BaseUserManager
from django.utils.translation import gettext_lazy as _

from apps.accounts.choice import CustomUserRoleChoices


class CustomUserManager(BaseUserManager):
    def create_user(self, username, password=None, **extra_fields):
        if not username:
            raise ValueError(_('The username field must be set'))
        username = self.model.normalize_username(username)
        user = self.model(username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('role', CustomUserRoleChoices.SUPERADMIN)

        return self.create_user(username, password, **extra_fields)
