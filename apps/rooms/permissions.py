from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        return request.user.role in ['admin', 'superadmin']


    def has_object_permission(self, request, view, obj):
        return request.user.role in ['admin', 'superadmin']


class CreateRoomPermission(BasePermission):
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        if request.method == 'POST':
            return request.user.role in ['admin', 'superadmin']

        return False