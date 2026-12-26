from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import UserProfile
from bookings.models import Booking
from .forms import EquipmentForm, ReviewForm
from .models import Equipment, EquipmentCategory, Review


def home(request):
    query = request.GET.get("q", "")
    location = request.GET.get("location", "")
    categories = EquipmentCategory.objects.all()
    equipment = Equipment.objects.filter(availability_status=Equipment.Availability.AVAILABLE).select_related("owner", "category")
    if query:
        equipment = equipment.filter(name__icontains=query)
    if location:
        equipment = equipment.filter(Q(village__icontains=location) | Q(district__icontains=location) | Q(state__icontains=location))
    featured = equipment[:6]
    recent = Equipment.objects.select_related("owner", "category")[:6]
    if query or location:
        return redirect(f"/equipment/?q={query}&location={location}")
    return render(request, "home.html", {
        "categories": categories,
        "featured": featured,
        "recent": recent,
    })


def equipment_list(request):
    equipment = Equipment.objects.select_related("owner", "category").all()
    query = request.GET.get("q", "")
    category = request.GET.get("category", "")
    location = request.GET.get("location", "")
    minimum = request.GET.get("min_price", "")
    maximum = request.GET.get("max_price", "")
    availability = request.GET.get("availability", "")
    if query:
        equipment = equipment.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category:
        equipment = equipment.filter(category_id=category)
    if location:
        equipment = equipment.filter(Q(village__icontains=location) | Q(district__icontains=location) | Q(state__icontains=location))
    if minimum:
        equipment = equipment.filter(hourly_price__gte=minimum)
    if maximum:
        equipment = equipment.filter(hourly_price__lte=maximum)
    if availability:
        equipment = equipment.filter(availability_status=availability)
    return render(request, "equipment_list.html", {
        "equipment": equipment,
        "categories": EquipmentCategory.objects.all(),
    })


def equipment_detail(request, pk):
    item = get_object_or_404(Equipment.objects.select_related("owner", "category"), pk=pk)
    try:
        owner_profile = item.owner.profile
    except UserProfile.DoesNotExist:
        owner_profile = None
    reviews = item.reviews.select_related("reviewer").all()
    review_form = ReviewForm(request.POST or None)
    if request.method == "POST" and request.user.is_authenticated and "review" in request.POST:
        review_form = ReviewForm(request.POST)
        if review_form.is_valid():
            Review.objects.update_or_create(
                equipment=item,
                reviewer=request.user,
                defaults={
                    "rating": review_form.cleaned_data["rating"],
                    "comment": review_form.cleaned_data["comment"],
                },
            )
            messages.success(request, "Review submitted.")
            return redirect("equipment_detail", pk=pk)
    return render(request, "equipment_detail.html", {
        "item": item,
        "owner_profile": owner_profile,
        "reviews": reviews,
        "review_form": review_form,
    })


@login_required
def add_equipment(request):
    form = EquipmentForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        item = form.save(commit=False)
        item.owner = request.user
        item.save()
        messages.success(request, "Equipment listed successfully.")
        return redirect("equipment_detail", pk=item.pk)
    return render(request, "add_equipment.html", {"form": form, "mode": "Add"})


@login_required
def edit_equipment(request, pk):
    item = get_object_or_404(Equipment, pk=pk, owner=request.user)
    form = EquipmentForm(request.POST or None, request.FILES or None, instance=item)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Equipment updated successfully.")
        return redirect("equipment_detail", pk=item.pk)
    return render(request, "add_equipment.html", {"form": form, "mode": "Edit", "item": item})


@login_required
def delete_equipment(request, pk):
    item = get_object_or_404(Equipment, pk=pk, owner=request.user)
    if request.method == "POST":
        item.delete()
        messages.success(request, "Equipment deleted.")
        return redirect("my_equipment")
    return render(request, "confirm_delete.html", {"item": item})


@login_required
def my_equipment(request):
    return render(request, "my_equipment.html", {"equipment": Equipment.objects.filter(owner=request.user)})

# Create your views here.
