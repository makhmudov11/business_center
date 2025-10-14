from django.contrib import admin

from apps.booking.models import Booking


# Register your models here.
@admin.register(Booking)
class AdminBooking(admin.ModelAdmin):
    list_display = ['id', 'user', 'room', 'start_date', 'end_date', 'status']