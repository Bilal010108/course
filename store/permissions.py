from tabnanny import check

from rest_framework import permissions



class CheckCreate(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.user_role in 'teacher''admin':
            return True


class CheckCreateCertificat(permissions.BasePermission):
    def  has_permission(self, request, view):
        if request.user.user_role in 'teacher''admin':
            return True

class CheckCreateLesson(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.user.user_role in 'teacher''admin':
            return True





