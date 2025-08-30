from django.urls import path
from .views import CheckoutAPIView, AllSalesView, TotalSalesAPIView, DailyCustomersView

urlpatterns = [
    path('checkout/', CheckoutAPIView.as_view(), name='checkout'),
    path('sales/', AllSalesView.as_view(), name='all-sales'),
    path('total-sales/', TotalSalesAPIView.as_view(), name='total-sales'),
    path('daily-customers/', DailyCustomersView.as_view(), name='daily-customers'),
]
