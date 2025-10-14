from django.contrib import admin

from apps.rooms.models import Room


@admin.register(Room)
class AdminRoom(admin.ModelAdmin):
    list_display = ['id', 'name', 'floor', 'room_number', 'is_available']