from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from apps.patients.views import PatientViewSet
from apps.doctors.views import DoctorViewSet
from apps.mappings.views import MappingViewSet
from apps.authentication import urls as auth_urls
from apps.patients import urls as patients_urls
from apps.doctors import urls as doctors_urls
from apps.mappings import urls as mappings_urls

urlpatterns = [
    
    path("admin/", admin.site.urls),
    path("api/auth/", include("apps.authentication.urls")),
    path("api/patients/", include("apps.patients.urls")),
    path("api/doctors/", include("apps.doctors.urls")),
    path("api/mappings/", include("apps.mappings.urls")),
]
