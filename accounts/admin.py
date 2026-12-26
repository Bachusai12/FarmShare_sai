from django.contrib import admin

from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "mobile_number", "village", "district", "state")
    search_fields = ("user__username", "user__email", "village", "district")

# Register your models here.
