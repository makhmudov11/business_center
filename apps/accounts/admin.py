from django.contrib import admin

from apps.accounts.models import CustomUser


# Register your models here.

@admin.register(CustomUser)
class AdminCustomUser(admin.ModelAdmin):
    list_display = ['id', 'username', 'role']