from rest_framework import serializers

from apps.accounts.serializers import UserSerializer
from apps.rooms.models import Room


class RoomSerializer(serializers.ModelSerializer):
    created_by = UserSerializer
    class Meta:
        model = Room
        fields = ['name', 'room_number', 'floor', 'capacity',
                  'description', 'price_per_hour', 'is_available',
                  'image', 'created_by', 'created_at']

