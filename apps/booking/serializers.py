from django.utils.dateparse import parse_datetime
from rest_framework import serializers, status

from apps.accounts.serializers import UserSerializer
from apps.booking.models import Booking
from apps.rooms.models import Room
from apps.rooms.serializers import RoomSerializer


class BookingSerializer(serializers.ModelSerializer):
    user = UserSerializer()
    room = RoomSerializer()

    class Meta:
        model = Booking
        fields = ['id', 'user', 'room', 'start_date', 'end_date',
                  'status', 'created_at']
        read_only_fields = ['status', 'created_at', 'user', 'room']

    def create(self, validated_data):
        request = self.context['request']
        room_id = request.data.get('room')
        start_date = parse_datetime(request.data.get('start_date'))
        end_date = parse_datetime(request.data.get('end_date'))

        if not room_id:
            raise serializers.ValidationError('Xona haqida malumot yoq',
                                              code=status.HTTP_400_BAD_REQUEST)
        if not start_date or not end_date:
            raise serializers.ValidationError('Sana formati xato',
                                              code=status.HTTP_400_BAD_REQUEST)
        if start_date >= end_date:
            raise serializers.ValidationError('Bunday muddatga bron qilish iloji yoq')
        try:
            room = Room.objects.get(id=room_id, is_available=True)
        except Room.DoesNotExist:
            raise serializers.ValidationError('Xona topilmadi',
                                              code=status.HTTP_404_NOT_FOUND)

        booking = Booking.objects.create(
            user=request.user,
            room=room,
            start_date=start_date,
            end_date=end_date
        )
        room.is_available = False
        room.save()

        booking.update_status()
        return booking
