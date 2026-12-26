from django.urls import path

from . import views

urlpatterns = [
    path("create/<int:equipment_id>/", views.create_booking, name="create_booking"),
    path("my/", views.my_bookings, name="my_bookings"),
    path("incoming/", views.incoming_requests, name="incoming_requests"),
    path("<int:pk>/<str:status>/", views.update_booking_status, name="update_booking_status"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
