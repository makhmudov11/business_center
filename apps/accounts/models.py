from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.accounts.choice import CustomUserRoleChoices
from apps.accounts.managers import CustomUserManager
from apps.utils.base import BaseCreateUpdateModel





class CustomUser(AbstractUser, BaseCreateUpdateModel):
    first_name = models.CharField(max_length=255, blank=True, null=True)
    last_name = models.CharField(max_length=255, blank=True, null=True)
    phone_number = models.CharField(max_length=255, blank=True, null=True)
    role = models.CharField(
        max_length=20,
        choices=CustomUserRoleChoices.choices,
        default=CustomUserRoleChoices.USER,
    )
    password2 = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(blank=True, null=True, unique=True)

    objects = CustomUserManager()

    USERNAME_FIELD = 'username'
    EMAIL_FIELD = None

    def __str__(self):
        return f'{self.username}'

    def get_full_name(self):
        if self.first_name or self.last_name:
            return self.first_name or self.last_name
        return self.username

    class Meta:
        db_table = 'custom_user'
        verbose_name = 'CustomUser'
        verbose_name_plural = 'CustomUsers'
        ordering = ['id']
