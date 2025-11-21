from rest_framework.routers import DefaultRouter
from .views import MappingViewSet
from django.urls import path, include

router = DefaultRouter()
router.register("", MappingViewSet, basename="mappings")

urlpatterns = [
    path("", include(router.urls)),
]
