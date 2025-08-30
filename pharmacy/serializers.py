from rest_framework import serializers, viewsets
from rest_framework.filters import SearchFilter
from .models import Medicine, MedicineDemand


class MedicineSerializer(serializers.ModelSerializer):

    class Meta:
        model = Medicine
        fields = '__all__'

    # --- Field-level validation ---
    def validate_barcode(self, value):
        if not value.isdigit():  # only numbers
            raise serializers.ValidationError(
                "Barcode must contain only digits."
            )
        if not value.strip():
            raise serializers.ValidationError("Barcode cannot be empty.")

        # Duplicate check (excluding current instance in updates)
        qs = Medicine.objects.filter(
            barcode=value
        )
        if self.instance:
            qs = qs.exclude(id=self.instance.id)
        if qs.exists():
            raise serializers.ValidationError("This barcode is already in use.")

        return value

    def validate_name(self, value):
        if not value.strip():
            raise serializers.ValidationError("Name cannot be empty.")

        # Duplicate check (excluding current instance in updates)
        qs = Medicine.objects.filter(name__iexact=value.strip())
        if self.instance:
            qs = qs.exclude(id=self.instance.id)
        if qs.exists():
            raise serializers.ValidationError(
                "A medicine with this name already exists."
            )

        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Price must be a positive number."
            )
        return value

    def validate_quantity(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "Quantity must be a positive number."
            )
        return value


class MedicineDemandSerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicineDemand
        fields = [
            'id', 'customer_name', 'medicine_name', 
            'quantity', 'created_at', 'updated_at'
        ]


class MedicineViewSet(viewsets.ModelViewSet):
    queryset = Medicine.objects.all()
    serializer_class = MedicineSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'barcode']
    lookup_field = 'id'  # default is 'pk'


class MedicineDemandViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MedicineDemand.objects.all()
    serializer_class = MedicineDemandSerializer
    filter_backends = [SearchFilter]
    search_fields = ['medicine__name']
    lookup_field = 'id'
