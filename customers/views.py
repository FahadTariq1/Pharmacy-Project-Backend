from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny

from .models import Customer
from .serializers import CheckoutSerializer
from .serializers import AllSaleSerializer
from django.db.models import Sum, Count
from django.db.models.functions import TruncDate
from django.db.models.functions import Cast
from django.db.models import DateField

from django.db.models import Func

class SQLiteTruncDate(Func):
    function = "DATE"
    template = "%(function)s(%(expressions)s)"

class CheckoutAPIView(APIView):
    def post(self, request):
        serializer = CheckoutSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": "Checkout successful", "data": serializer.data}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AllSalesView(APIView):
    def get(self, request):
        customers = Customer.objects.all().order_by('-date')
        serializer = AllSaleSerializer(customers, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

class TotalSalesAPIView(APIView):
    def get(self, request):
        stats = Customer.objects.aggregate(
            total_sales=Sum('bill'),
            total_customers=Count('id')
        )
        return Response({
            'total_sales': stats['total_sales'] or 0,
            'total_customers': stats['total_customers'] or 0
        }, status=status.HTTP_200_OK)
    

class DailyCustomersView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        try:
            # Cast datetime to date for correct grouping
            data = (
                Customer.objects
                .annotate(date_only=Cast('date', output_field=DateField()))
                .values('date_only')
                .annotate(
                    customers=Count('id'),
                    sales=Sum('bill')  # assuming 'bill' is total sale amount for the customer
                )
                .order_by('date_only')
            )

            result = [
                {
                    "date": item["date_only"].strftime("%Y-%m-%d"),
                    "customers": item["customers"],
                    "sales": item["sales"] or 0,  # default 0 if None
                }
                for item in data
            ]

            return Response(result)
        except Exception as e:
            return Response({"error": str(e)}, status=500)