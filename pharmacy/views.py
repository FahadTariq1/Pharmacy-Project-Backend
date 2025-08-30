from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from pharmacy.models import Medicine
from customers.models import Customer
from .serializers import MedicineSerializer
from datetime import date


class MedicineViewSet(ModelViewSet):
    queryset = Medicine.objects.all()
    serializer_class = MedicineSerializer
    filter_backends = [SearchFilter]
    search_fields = ['name', 'barcode']
    lookup_field = 'id'  # optional, default is 'pk'


class ExpiredMedicinesView(APIView):
    def get(self, request):
        today = timezone.now().date()
        expired = Medicine.objects.filter(expiry_date__lt=today)
        serializer = MedicineSerializer(expired, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ExpiredMedicinesCountView(APIView):
    def get(self, request):
        expired_count = Medicine.objects.filter(
            expiry_date__lt=date.today()
        ).count()
        return Response(
            {'count': expired_count}, 
            status=status.HTTP_200_OK
        )


class OutOfStockCountView(APIView):
    def get(self, request):
        out_of_stock_count = Medicine.objects.filter(quantity=0).count()
        return Response(
            {'count': out_of_stock_count}, 
            status=status.HTTP_200_OK
        )


class CustomersServedCountView(APIView):
    def get(self, request):
        total_customers = Customer.objects.count()
        return Response(
            {'total_customers_served': total_customers}, 
            status=status.HTTP_200_OK
        )


class MedicineDemandViewSet(ModelViewSet):
    from .serializers import MedicineDemandSerializer
    from pharmacy.models import MedicineDemand
    
    queryset = MedicineDemand.objects.all()
    serializer_class = MedicineDemandSerializer
    filter_backends = [SearchFilter]
    search_fields = ['customer_name', 'medicine_name']
    lookup_field = 'id'