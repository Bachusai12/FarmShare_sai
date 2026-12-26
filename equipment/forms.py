from django import forms

from .models import Equipment, Review


class EquipmentForm(forms.ModelForm):
    class Meta:
        model = Equipment
        fields = (
            "name", "category", "description", "image", "village", "district", "state",
            "hourly_price", "daily_price", "availability_status",
        )
        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "image": forms.ClearableFileInput(attrs={
                "accept": "image/*",
                "capture": "environment",
            }),
        }
        labels = {
            "name": "Equipment name",
            "category": "Equipment type",
            "description": "Description",
            "image": "Equipment photo",
            "village": "Village",
            "district": "District",
            "state": "State",
            "hourly_price": "Price per hour (₹)",
            "daily_price": "Price per day (₹)",
            "availability_status": "Availability",
        }
        help_texts = {
            "name": "Give your equipment a short, clear name.",
            "category": "Choose the closest equipment type.",
            "description": "Mention the condition and any useful details renters should know.",
            "image": "On a phone, choose the camera to take a photo or select one from your gallery.",
            "village": "Renters will use this location to find equipment nearby.",
            "hourly_price": "Enter 0 if you do not offer hourly rental.",
            "daily_price": "Enter 0 if you do not offer daily rental.",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            self.fields["image"].required = False


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ("rating", "comment")
