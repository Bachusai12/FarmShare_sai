from rest_framework import serializers, viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Booking


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = "__all__"
        read_only_fields = ("customer", "duration", "total_amount", "status")


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.select_related("equipment", "customer").all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(customer=self.request.user) | self.queryset.filter(equipment__owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)
