from django.db import models

from apps.accounts.models import CustomUser
from apps.utils.base import BaseCreateUpdateModel


class Room(BaseCreateUpdateModel):
    name = models.CharField(max_length=200, null=True, blank=True)
    room_number = models.CharField(max_length=50, null=True, blank=True)
    floor = models.PositiveSmallIntegerField(db_index=True)
    capacity = models.PositiveSmallIntegerField()
    description = models.TextField(null=True, blank=True)
    price_per_hour = models.DecimalField(max_digits=20, decimal_places=2, null=True, blank=True)
    is_available = models.BooleanField(default=True)
    image = models.ImageField(upload_to='rooms/', null=True, blank=True)

    created_by = models.ForeignKey(CustomUser,
                                   on_delete=models.SET_NULL,
                                   null=True,
                                   related_name='user_created_by_rooms')
    updated_by = models.ForeignKey(CustomUser,
                                   on_delete=models.SET_NULL,
                                   null=True,
                                   related_name='user_updated_by_rooms')

    class Meta:
        db_table = 'room'


    def __str__(self):
        return self.name or self.room_number
