from rest_framework import viewsets, permissions
from .models import Doctor
from .serializers import DoctorSerializer

class DoctorViewSet(viewsets.ModelViewSet):
    """
    Doctor CRUD:
    - List / Retrieve: allowed to any (or authenticated based on settings)
    - Create / Update / Delete: only authenticated users
    """
    queryset = Doctor.objects.all().order_by("-created_at")
    serializer_class = DoctorSerializer

    def get_permissions(self):
        # create/update/delete require authentication
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [permissions.IsAuthenticated()]
        # list/retrieve allowed to anyone (or change to IsAuthenticated() if you want)
        return [permissions.AllowAny()]
