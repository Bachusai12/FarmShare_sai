from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter

from accounts.api import ProfileViewSet
from accounts.api import register_api
from equipment.api import EquipmentViewSet
from bookings.api import BookingViewSet

router = DefaultRouter()
router.register("profiles", ProfileViewSet, basename="profile")
router.register("equipment", EquipmentViewSet, basename="equipment-api")
router.register("bookings", BookingViewSet, basename="booking-api")

urlpatterns = [
    path("auth/register/", register_api, name="api-register"),
    path("auth/token/", obtain_auth_token, name="api-token"),
    path("", include(router.urls)),
]
