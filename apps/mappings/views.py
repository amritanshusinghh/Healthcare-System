from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import PatientDoctorMapping
from .serializers import MappingCreateSerializer, MappingListSerializer
from apps.patients.models import Patient
from apps.doctors.serializers import DoctorSerializer
from apps.doctors.models import Doctor

class MappingViewSet(viewsets.ModelViewSet):
    """
    Mapping endpoints:
    - create: assign a doctor to a patient (patient must belong to request.user)
    - list: mappings assigned by requesting user
    - retrieve: detail for a mapping (assigned_by must match or you can allow)
    - destroy: only assigned_by can delete
    - Custom action: GET /mappings/patient/<patient_id>/ -> doctors assigned to that patient (owner only)
    """
    queryset = PatientDoctorMapping.objects.all().order_by("-created_at")
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.action in ["create"]:
            return MappingCreateSerializer
        return MappingListSerializer

    def get_queryset(self):
        # Only show mappings assigned by the current user
        user = self.request.user
        return PatientDoctorMapping.objects.filter(assigned_by=user).order_by("-created_at")

    def perform_destroy(self, instance):
        # only assigned_by can delete mapping
        if instance.assigned_by != self.request.user:
            from rest_framework.exceptions import PermissionDenied
            raise PermissionDenied("You are not allowed to delete this mapping.")
        instance.delete()

    @action(detail=False, methods=["get"], url_path=r"patient/(?P<patient_id>\d+)")
    def for_patient(self, request, patient_id=None):
        """
        GET /api/mappings/patient/<patient_id>/ 
        Returns doctors assigned to a patient (only if patient.created_by == request.user)
        """
        patient = get_object_or_404(Patient, id=patient_id)
        if patient.created_by != request.user:
            return Response({"detail": "Not allowed."}, status=status.HTTP_403_FORBIDDEN)
        mappings = PatientDoctorMapping.objects.filter(patient=patient)
        doctors = [DoctorSerializer(m.doctor).data for m in mappings]
        return Response({"patient": patient_id, "doctors": doctors}, status=status.HTTP_200_OK)
