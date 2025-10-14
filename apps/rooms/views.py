from rest_framework.generics import RetrieveUpdateDestroyAPIView, ListCreateAPIView

from apps.rooms.models import Room
from apps.rooms.permissions import IsAdmin, CreateRoomPermission
from apps.rooms.serializers import RoomSerializer


class RoomListCreateAPIView(ListCreateAPIView):
    permission_classes = [CreateRoomPermission]
    serializer_class = RoomSerializer

    def get_queryset(self):
        queryset = Room.objects.filter(is_available=True)
        params = self.request.query_params

        floor = params.get('floor')
        capacity = params.get('capacity')

        if floor:
            queryset = queryset.filter(floor=int(floor))
        if capacity:
            queryset = queryset.filter(capacity=int(capacity))

        return queryset


class RoomRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdmin]
    serializer_class = RoomSerializer
    queryset = Room.objects.all()
