from datetime import datetime
from decimal import Decimal

from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone

from .models import Booking


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ("booking_date", "start_time", "end_time", "rental_type")
        widgets = {
            "booking_date": forms.DateInput(attrs={"type": "date"}),
            "start_time": forms.TimeInput(attrs={"type": "time"}),
            "end_time": forms.TimeInput(attrs={"type": "time"}),
        }

    def __init__(self, *args, equipment=None, customer=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.equipment = equipment
        self.customer = customer

    def clean(self):
        cleaned = super().clean()
        booking_date = cleaned.get("booking_date")
        start_time = cleaned.get("start_time")
        end_time = cleaned.get("end_time")
        rental_type = cleaned.get("rental_type")
        if not all([booking_date, start_time, end_time, rental_type]):
            return cleaned
        if booking_date < timezone.localdate():
            raise ValidationError("Booking date cannot be in the past.")
        if self.customer and self.equipment and self.customer == self.equipment.owner:
            raise ValidationError("You cannot book your own equipment.")
        if self.equipment.availability_status != "available":
            raise ValidationError("This equipment is not available for booking.")
        if rental_type == Booking.RentalType.HOURLY:
            seconds = (
                datetime.combine(booking_date, end_time) -
                datetime.combine(booking_date, start_time)
            ).total_seconds()
            if seconds <= 0:
                raise ValidationError("End time must be after start time.")
            duration = Decimal(str(seconds / 3600)).quantize(Decimal("0.01"))
            rate = self.equipment.hourly_price
        else:
            duration = Decimal("1")
            rate = self.equipment.daily_price
        cleaned["duration"] = duration
        cleaned["total_amount"] = (duration * rate).quantize(Decimal("0.01"))
        return cleaned
