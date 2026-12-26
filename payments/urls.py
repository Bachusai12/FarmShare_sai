from django.urls import path

from .views import earnings

urlpatterns = [
    path("earnings/", earnings, name="earnings"),
]
