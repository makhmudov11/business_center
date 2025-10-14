from django.urls import path

from apps.booking.views import BookingListCreateAPIView, AdminListAPIView, BookingRetrieveDestroyAPIView, \
    BookinCancelRetrieveUpdateAPIView

app_name = 'booking'

urlpatterns = [
    path('', BookingListCreateAPIView.as_view(), name='list_create_booking'),
    path('all/', AdminListAPIView.as_view(), name='all_bookings_admin'),
    path('<int:pk>/', BookingRetrieveDestroyAPIView.as_view(), name='booking_detail'),
    path('<int:pk>/cancel/', BookinCancelRetrieveUpdateAPIView.as_view(), name='book_cancelled'),
]