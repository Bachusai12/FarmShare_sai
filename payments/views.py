from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from .models import Payment


@login_required
def earnings(request):
    payments = Payment.objects.filter(owner=request.user).select_related("booking", "customer")
    return render(request, "payments.html", {"payments": payments})

# Create your views here.
