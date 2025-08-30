from rest_framework import serializers
from .models import Customer

class CheckoutSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id', 'name', 'phone', 'bill', 'medicines']


class AllSaleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ['id', 'name', 'phone', 'bill', 'medicines', 'date']