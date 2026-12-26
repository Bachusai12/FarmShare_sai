from django.contrib import admin

from .models import Booking


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("equipment", "customer", "booking_date", "status", "total_amount")
    list_filter = ("status", "rental_type", "booking_date")
    search_fields = ("equipment__name", "customer__username")

# Register your models here.
