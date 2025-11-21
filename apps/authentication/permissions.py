from rest_framework import permissions

class IsOwner(permissions.BasePermission):
    """
    Object-level permission to only allow owners to edit objects.
    (Not used for user model here but available)
    """
    def has_object_permission(self, request, view, obj):
        return getattr(obj, "user", None) == request.user
