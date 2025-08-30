from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    MedicineViewSet, 
    ExpiredMedicinesView, 
    OutOfStockCountView, 
    ExpiredMedicinesCountView,
    MedicineDemandViewSet,
    CustomersServedCountView
)


router = DefaultRouter()
router.register(r'medicines', MedicineViewSet, basename='medicine')
router.register(
    r'medicine-demands', 
    MedicineDemandViewSet, 
    basename='medicine-demand'
)

urlpatterns = [
    path('', include(router.urls)),
    path('expired/', ExpiredMedicinesView.as_view(), name='expired-medicines'),    
    path(
        'out-of-stock-count/', 
        OutOfStockCountView.as_view(), 
        name='out-of-stock-count'
    ),
    path(
        'expired-count/', 
        ExpiredMedicinesCountView.as_view(), 
        name='expired-count'
    ),
    path(
        'customers-served-count/', 
        CustomersServedCountView.as_view(), 
        name='customers-served-count'
    ),
]
