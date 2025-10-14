from django.core.exceptions import ValidationError
from django.utils import timezone

from django.db import models

from apps.accounts.models import CustomUser
from apps.rooms.models import Room
from apps.utils.base import BaseCreateUpdateModel


class Booking(BaseCreateUpdateModel):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('active', 'Active'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]
    user = models.ForeignKey(CustomUser, on_delete=models.SET_NULL, null=True, related_name='user_bookings')
    room = models.ForeignKey(Room, on_delete=models.SET_NULL, null=True, related_name='room_bookings')
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='pending')

    def clean(self):
        """Har doim validatsiya uchun chaqiriladi (admin va API uchun)."""
        if self.start_date >= self.end_date:
            raise ValidationError("Bunday muddatda bron qilish mumkin emas — boshlanish va tugash sanalari noto‘g‘ri.")
        if self.start_date < timezone.now():
            raise ValidationError("O‘tib ketgan sanaga bron qilish mumkin emas.")

    def update_status(self):
        now = timezone.now()

        if self.start_date < self.end_date:
            if now < self.start_date:
                self.status = 'pending'
            elif self.start_date <= now <= self.end_date:
                self.status = 'active'
            elif self.end_date <= now:
                self.status = 'completed'
            self.save()
        return self

    def save(self, *args, **kwargs):
        if not self.pk and self.room:
            self.room.is_available = False
            self.room.save()

        elif self.end_date < timezone.now() and self.room:
            self.room.is_available = True
            self.room.save()
        super().save(*args, **kwargs)


    def __str__(self):
        if self.room:
            room_info = self.room.name or self.room.id
        else:
            room_info = "No room"

        return f"{self.user.username} - {room_info}, boshlanish vaqti: {self.start_date}"

    class Meta:
        db_table = 'booking'