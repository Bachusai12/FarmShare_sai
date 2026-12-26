from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from equipment.models import Equipment


class Booking(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        ACCEPTED = "accepted", "Accepted"
        REJECTED = "rejected", "Rejected"
        CANCELLED = "cancelled", "Cancelled"
        COMPLETED = "completed", "Completed"

    class RentalType(models.TextChoices):
        HOURLY = "hourly", "Hourly"
        DAILY = "daily", "Daily"

    equipment = models.ForeignKey(Equipment, on_delete=models.PROTECT, related_name="bookings")
    customer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="bookings")
    booking_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    rental_type = models.CharField(max_length=10, choices=RentalType.choices)
    duration = models.DecimalField(max_digits=8, decimal_places=2)
    total_amount = models.DecimalField(max_digits=12, decimal_places=2)
    status = models.CharField(max_length=12, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.CheckConstraint(check=models.Q(duration__gt=0), name="booking_duration_positive"),
            models.CheckConstraint(check=models.Q(total_amount__gte=0), name="booking_amount_nonnegative"),
        ]

    def clean(self):
        if self.customer_id and self.equipment_id and self.customer_id == self.equipment.owner_id:
            raise ValidationError("You cannot book your own equipment.")
        if self.booking_date and self.booking_date < timezone.localdate():
            raise ValidationError("Booking date cannot be in the past.")
        if self.start_time and self.end_time and self.rental_type == self.RentalType.HOURLY and self.end_time <= self.start_time:
            raise ValidationError("End time must be after start time.")

    def __str__(self):
        return f"{self.equipment.name} booking #{self.pk}"

# Create your models here.
