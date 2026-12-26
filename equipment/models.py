from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.db import models


class EquipmentCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    icon = models.CharField(max_length=50, default="fa-tractor")
    image = models.ImageField(upload_to="categories/", blank=True, null=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Equipment categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Equipment(models.Model):
    class Availability(models.TextChoices):
        AVAILABLE = "available", "Available"
        RENTED = "rented", "Rented"
        UNAVAILABLE = "unavailable", "Unavailable"

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="equipment")
    category = models.ForeignKey(EquipmentCategory, on_delete=models.PROTECT, related_name="equipment")
    name = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to="equipment/")
    village = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    hourly_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    daily_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    availability_status = models.CharField(max_length=20, choices=Availability.choices, default=Availability.AVAILABLE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name

    @property
    def location(self):
        return f"{self.village}, {self.district}, {self.state}"


class Review(models.Model):
    equipment = models.ForeignKey(Equipment, on_delete=models.CASCADE, related_name="reviews")
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name="reviews")
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("equipment", "reviewer")
        ordering = ["-created_at"]

# Create your models here.
