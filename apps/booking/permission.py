from django.template.context_processors import request
from rest_framework.permissions import BasePermission, SAFE_METHODS


class BookingPermission(BasePermission):

    def has_permission(self, request, view):
        if request.method in ['GET', 'POST']:
            return request.user.is_authenticated
        return request.user.role in ['admin', 'superadmin']

class AdminListBookingPermission(BasePermission):

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return request.user.is_authenticated and request.user.role in ['admin', 'superadmin']
        return False

class BookingRetrieveDestroyPermission(BasePermission):

    def has_object_permission(self, request, view, obj):
        if not request.user.is_authenticated:
            return False

        if request.method == 'GET':
            if request.user.role in ['admin', 'superadmin']:
                return True
            return  obj.user == request.user
        return request.user.role in ['admin', 'superadmin']

class BookingCancelPermission(BasePermission):
    def has_object_permission(self, request, view, obj):
        if not request.user.is_authenticated:
            return False

        return request.user.role in ['admin', 'superadmin']