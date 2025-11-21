from rest_framework import serializers
from .models import Patient

class PatientSerializer(serializers.ModelSerializer):
    created_by = serializers.ReadOnlyField(source="created_by.email")

    class Meta:
        model = Patient
        fields = ("id", "name", "age", "gender", "address", "phone", "created_by", "created_at")
        read_only_fields = ("id", "created_by", "created_at")

    def create(self, validated_data):
        request = self.context.get("request")
        user = request.user
        return Patient.objects.create(created_by=user, **validated_data)
