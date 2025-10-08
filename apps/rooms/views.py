from django.shortcuts import render
from rest_framework import generics
from rest_framework.generics import ListAPIView, RetrieveUpdateDestroyAPIView, ListCreateAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated

from apps.rooms.models import Room
from apps.rooms.permissions import IsAdmin, CreateRoomPermission
from apps.rooms.serializers import RoomSerializer


class RoomListCreateAPIView(ListCreateAPIView):
    permission_classes = [CreateRoomPermission]
    serializer_class = RoomSerializer

    def get_queryset(self):
        return Room.objects.filter(is_available=True)

class RoomRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdmin]
    serializer_class = RoomSerializer
    queryset = Room.objects.all()


