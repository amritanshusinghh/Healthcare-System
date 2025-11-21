from django.contrib import admin
from .models import PatientDoctorMapping

@admin.register(PatientDoctorMapping)
class MappingAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "doctor", "assigned_by", "created_at")
    search_fields = ("patient__name", "doctor__name", "assigned_by__email")
    ordering = ("-created_at",)
