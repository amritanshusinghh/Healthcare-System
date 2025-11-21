from rest_framework import viewsets, permissions
from .models import Patient
from .serializers import PatientSerializer
from .permissions import IsOwnerOrReadOnly
from rest_framework.exceptions import NotFound

class PatientViewSet(viewsets.ModelViewSet):
    queryset = Patient.objects.all().order_by("-created_at")
    serializer_class = PatientSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [permissions.IsAuthenticated()]
        return [permissions.IsAuthenticated(), IsOwnerOrReadOnly()]

    def get_queryset(self):
        # GET /api/patients/ -> return patients created by the authenticated user
        user = self.request.user
        if self.action == "list":
            return Patient.objects.filter(created_by=user).order_by("-created_at")
        return Patient.objects.all()
