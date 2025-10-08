from django.urls import path

from apps.rooms.views import RoomListCreateAPIView, RoomRetrieveUpdateDestroyAPIView

app_name = 'rooms'

urlpatterns = [
    path('', RoomListCreateAPIView.as_view(), name='list'),
    path('<int:pk>/', RoomRetrieveUpdateDestroyAPIView.as_view(), name='crud')
]