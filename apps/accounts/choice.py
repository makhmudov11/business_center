from django.db import models


class CustomUserRoleChoices(models.TextChoices):
    ADMIN = "admin"
    SUPERADMIN = "superadmin"
    DIRECTOR = "director"
    MANAGER = "manager"
    USER = "user"