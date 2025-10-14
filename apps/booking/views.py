from django.shortcuts import render
from rest_framework import status
from rest_framework.generics import ListCreateAPIView, ListAPIView, RetrieveDestroyAPIView, RetrieveUpdateAPIView
from rest_framework.response import Response

from apps.booking.models import Booking
from apps.booking.permission import BookingPermission, AdminListBookingPermission, BookingRetrieveDestroyPermission, \
    BookingCancelPermission
from apps.booking.serializers import BookingSerializer


class BookingListCreateAPIView(ListCreateAPIView):
    permission_classes = [BookingPermission]
    serializer_class = BookingSerializer

    def get_queryset(self):
        if self.request.user.role in ['admin', 'superadmin']:
            queryset = Booking.objects.all()
        else:
            queryset = Booking.objects.filter(user=self.request.user)

        return queryset

class AdminListAPIView(ListAPIView):
    permission_classes = [AdminListBookingPermission]
    serializer_class = BookingSerializer
    queryset = Booking.objects.all()

class BookingRetrieveDestroyAPIView(RetrieveDestroyAPIView):
    permission_classes = [BookingRetrieveDestroyPermission]
    serializer_class = BookingSerializer

    def get_queryset(self):
        if self.request.user.role in ['admin', 'superadmin']:
            queryset = Booking.objects.all()
        else:
            queryset = Booking.objects.filter(user=self.request.user)

        return queryset

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        self.perform_destroy(instance)
        return Response(
            {"message": "Booking muvaffaqiyatli o‘chirildi "},
            status=status.HTTP_200_OK
        )

class BookinCancelRetrieveUpdateAPIView(RetrieveUpdateAPIView):
    permission_classes = [BookingCancelPermission]
    serializer_class = BookingSerializer
    queryset = Booking.objects.all()

    def patch(self, request, *args, **kwargs):
        booking = self.get_object()

        self.check_object_permissions(request, booking)

        booking.status = 'cancelled'
        if booking.room:
            booking.room.is_available = True
            booking.room.save()
        booking.save()

        serializer = self.get_serializer(booking)
        return Response(
            data=serializer.data,
            status=status.HTTP_200_OK
        )