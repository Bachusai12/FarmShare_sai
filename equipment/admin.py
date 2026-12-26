from django.contrib import admin

from .models import Equipment, EquipmentCategory, Review


@admin.register(EquipmentCategory)
class EquipmentCategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "category", "availability_status", "hourly_price", "daily_price")
    list_filter = ("category", "availability_status", "state")
    search_fields = ("name", "owner__username", "district")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("equipment", "reviewer", "rating", "created_at")

# Register your models here.
