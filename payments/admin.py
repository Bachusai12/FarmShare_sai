from django.contrib import admin

# Register your models here.
from django.contrib import admin

from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("booking", "customer", "owner", "rental_amount", "status", "payment_date")
    list_filter = ("status",)
