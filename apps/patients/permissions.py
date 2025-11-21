from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Only allow owners (created_by) to edit/delete a patient.
    """

    def has_object_permission(self, request, view, obj):
        # Read permissions allowed to any authenticated users (or as per project settings)
        if request.method in permissions.SAFE_METHODS:
            return True
        return getattr(obj, "created_by", None) == request.user
