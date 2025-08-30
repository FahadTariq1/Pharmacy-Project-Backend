from django.contrib import admin
from .models import Medicine, MedicineDemand


@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'barcode', 'name', 'manufacturer', 
        'price', 'quantity', 'expiry_date'
    ]
    search_fields = ['name', 'barcode', 'manufacturer']
    list_filter = ['expiry_date']


@admin.register(MedicineDemand)
class MedicineDemandAdmin(admin.ModelAdmin):
    list_display = [
        'id', 'customer_name', 'medicine_name', 
        'quantity', 'created_at'
    ]
    search_fields = ['customer_name', 'medicine_name']
    list_filter = ['created_at', 'quantity']
    readonly_fields = ['created_at', 'updated_at']
