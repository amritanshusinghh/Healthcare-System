from rest_framework import serializers
from .models import PatientDoctorMapping
from apps.patients.models import Patient
from apps.doctors.models import Doctor
from apps.patients.serializers import PatientSerializer
from apps.doctors.serializers import DoctorSerializer

class MappingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientDoctorMapping
        fields = ("id", "patient", "doctor", "assigned_by", "created_at")
        read_only_fields = ("id", "assigned_by", "created_at")

    def validate(self, data):
        request = self.context.get("request")
        patient = data.get("patient")
        doctor = data.get("doctor")

        # ensure patient exists (DRF will do that via ForeignKey) and belongs to the user
        if patient.created_by != request.user:
            raise serializers.ValidationError("You can only assign doctors to your own patients.")

        # ensure doctor exists (DRF will handle FK), additional checks possible
        if not isinstance(doctor, Doctor):
            raise serializers.ValidationError("Doctor is invalid.")

        return data

    def create(self, validated_data):
        request = self.context.get("request")
        validated_data["assigned_by"] = request.user
        mapping, created = PatientDoctorMapping.objects.get_or_create(
            patient=validated_data["patient"],
            doctor=validated_data["doctor"],
            defaults={"assigned_by": request.user}
        )
        return mapping

class MappingListSerializer(serializers.ModelSerializer):
    patient = PatientSerializer(read_only=True)
    doctor = DoctorSerializer(read_only=True)
    assigned_by = serializers.ReadOnlyField(source="assigned_by.email")

    class Meta:
        model = PatientDoctorMapping
        fields = ("id", "patient", "doctor", "assigned_by", "created_at")
