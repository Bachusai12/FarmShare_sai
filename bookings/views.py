from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.db.models import Q, Sum
from django.shortcuts import get_object_or_404, redirect, render

from equipment.models import Equipment
from payments.models import Payment
from .forms import BookingForm
from .models import Booking


@login_required
@transaction.atomic
def create_booking(request, equipment_id):
    item = get_object_or_404(Equipment, pk=equipment_id)
    if item.owner == request.user:
        messages.error(request, "You cannot book your own equipment.")
        return redirect("equipment_detail", pk=item.pk)
    form = BookingForm(request.POST or None, equipment=item, customer=request.user)
    if request.method == "POST" and form.is_valid():
        booking = form.save(commit=False)
        booking.equipment = item
        booking.customer = request.user
        booking.duration = form.cleaned_data["duration"]
        booking.total_amount = form.cleaned_data["total_amount"]
        conflicts = Booking.objects.select_for_update().filter(
            equipment=item,
            booking_date=booking.booking_date,
            status__in=[Booking.Status.PENDING, Booking.Status.ACCEPTED],
        ).filter(
            Q(start_time__lt=booking.end_time, end_time__gt=booking.start_time)
        )
        if conflicts.exists():
            messages.error(request, "This equipment is already booked for the selected time.")
            return redirect("equipment_detail", pk=item.pk)
        booking.save()
        Payment.objects.create(
            booking=booking,
            customer=request.user,
            owner=item.owner,
            rental_amount=booking.total_amount,
            status=Payment.Status.PENDING,
        )
        messages.success(request, "Booking request submitted.")
        return redirect("my_bookings")
    return render(request, "create_booking.html", {"item": item, "form": form})


@login_required
def my_bookings(request):
    return render(request, "bookings.html", {
        "title": "My Bookings",
        "bookings": Booking.objects.filter(customer=request.user).select_related("equipment"),
    })


@login_required
def incoming_requests(request):
    return render(request, "bookings.html", {
        "title": "Incoming Requests",
        "incoming": True,
        "bookings": Booking.objects.filter(equipment__owner=request.user).select_related("equipment", "customer"),
    })


@login_required
@transaction.atomic
def update_booking_status(request, pk, status):
    booking = get_object_or_404(Booking.objects.select_related("equipment", "customer"), pk=pk)
    allowed_owner_statuses = {Booking.Status.ACCEPTED, Booking.Status.REJECTED, Booking.Status.COMPLETED}
    allowed_customer_statuses = {Booking.Status.CANCELLED}
    if status in allowed_owner_statuses and booking.equipment.owner != request.user:
        messages.error(request, "You are not allowed to update this booking.")
    elif status in allowed_customer_statuses and booking.customer != request.user:
        messages.error(request, "You are not allowed to cancel this booking.")
    elif status not in allowed_owner_statuses | allowed_customer_statuses:
        messages.error(request, "Invalid booking status.")
    else:
        if status == Booking.Status.ACCEPTED:
            conflicts = Booking.objects.select_for_update().filter(
                equipment=booking.equipment,
                booking_date=booking.booking_date,
                status=Booking.Status.ACCEPTED,
            ).exclude(pk=booking.pk).filter(
                Q(start_time__lt=booking.end_time, end_time__gt=booking.start_time)
            )
            if conflicts.exists():
                messages.error(request, "This time conflicts with another accepted booking.")
                return redirect("incoming_requests")
        booking.status = status
        booking.save(update_fields=["status", "updated_at"])
        if status in {Booking.Status.ACCEPTED, Booking.Status.COMPLETED}:
            payment = getattr(booking, "payment", None)
            if payment and status == Booking.Status.COMPLETED:
                payment.status = "paid"
                payment.save(update_fields=["status", "payment_date"])
        messages.success(request, f"Booking marked {status}.")
    return redirect("incoming_requests" if booking.equipment.owner == request.user else "my_bookings")


@login_required
def dashboard(request):
    equipment = Equipment.objects.filter(owner=request.user)
    incoming = Booking.objects.filter(equipment__owner=request.user)
    completed = incoming.filter(status=Booking.Status.COMPLETED)
    earnings = completed.aggregate(total=Sum("total_amount"))["total"] or 0
    return render(request, "dashboard.html", {
        "equipment_count": equipment.count(),
        "incoming_count": incoming.count(),
        "active_count": incoming.filter(status__in=[Booking.Status.PENDING, Booking.Status.ACCEPTED]).count(),
        "completed_count": completed.count(),
        "earnings": earnings,
        "recent_bookings": incoming.select_related("equipment", "customer")[:8],
    })

# Create your views here.
