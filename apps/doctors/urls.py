from rest_framework.routers import DefaultRouter
from .views import DoctorViewSet
from django.urls import path, include

router = DefaultRouter()
router.register("", DoctorViewSet, basename="doctors")

urlpatterns = [
    path("", include(router.urls)),
]
