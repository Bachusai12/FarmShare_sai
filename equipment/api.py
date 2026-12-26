from rest_framework import serializers, viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .models import Equipment


class EquipmentSerializer(serializers.ModelSerializer):
    owner_name = serializers.CharField(source="owner.get_full_name", read_only=True)
    location = serializers.CharField(read_only=True)

    class Meta:
        model = Equipment
        fields = ("id", "name", "category", "description", "image", "owner", "owner_name", "location",
                  "village", "district", "state", "hourly_price", "daily_price", "availability_status",
                  "created_at", "updated_at")
        read_only_fields = ("owner",)


class EquipmentViewSet(viewsets.ModelViewSet):
    queryset = Equipment.objects.select_related("owner", "category").all()
    serializer_class = EquipmentSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get_queryset(self):
        qs = super().get_queryset()
        search = self.request.query_params.get("search")
        category = self.request.query_params.get("category")
        location = self.request.query_params.get("location")
        if search:
            qs = qs.filter(name__icontains=search)
        if category:
            qs = qs.filter(category_id=category)
        if location:
            qs = qs.filter(district__icontains=location)
        return qs
