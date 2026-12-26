from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from accounts.models import UserProfile

from .forms import EquipmentForm
from .models import Equipment, EquipmentCategory


class EquipmentOwnerDetailsTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(
            username="farmer",
            first_name="Ravi",
            last_name="Kumar",
            password="safe-test-password",
        )
        self.category = EquipmentCategory.objects.get(slug="tractors")
        self.equipment = Equipment.objects.create(
            owner=self.owner,
            category=self.category,
            name="Farm tractor",
            description="A well-maintained tractor.",
            image="equipment/tractor.jpg",
            village="Greenfield",
            district="Central",
            state="Telangana",
            hourly_price="500.00",
            daily_price="3000.00",
        )

    def test_detail_shows_owner_name_village_and_contact_number(self):
        UserProfile.objects.create(
            user=self.owner,
            mobile_number="9876543210",
            village="Owner Village",
            district="Owner District",
            state="Telangana",
        )

        response = self.client.get(
            reverse("equipment_detail", args=[self.equipment.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Ravi Kumar")
        self.assertContains(response, "Owner Village")
        self.assertContains(response, "9876543210")
        self.assertContains(response, 'href="tel:9876543210"')

    def test_detail_uses_listing_village_if_owner_has_no_profile(self):
        response = self.client.get(
            reverse("equipment_detail", args=[self.equipment.pk])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Greenfield")
        self.assertNotContains(response, "Contact number:")

    def test_equipment_photo_input_supports_mobile_camera(self):
        self.assertEqual(
            EquipmentForm().fields["image"].widget.attrs["accept"],
            "image/*",
        )
        self.assertEqual(
            EquipmentForm().fields["image"].widget.attrs["capture"],
            "environment",
        )

    def test_add_equipment_page_explains_the_listing_steps(self):
        self.client.force_login(self.owner)
        response = self.client.get(reverse("add_equipment"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "About your equipment")
        self.assertContains(response, "Where can renters find it?")
        self.assertContains(response, "Set your rental prices")
        self.assertContains(response, "choose the camera")

# Create your tests here.
