from django.urls import path

from . import views

urlpatterns = [
    path("", views.equipment_list, name="equipment_list"),
    path("add/", views.add_equipment, name="add_equipment"),
    path("<int:pk>/", views.equipment_detail, name="equipment_detail"),
    path("<int:pk>/edit/", views.edit_equipment, name="edit_equipment"),
    path("<int:pk>/delete/", views.delete_equipment, name="delete_equipment"),
    path("manage/my-equipment/", views.my_equipment, name="my_equipment"),
]
