from django.db import models


class Medicine(models.Model):
    barcode = models.CharField(max_length=50, unique=True)  # new barcode field
    name = models.CharField(max_length=100)
    manufacturer = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    quantity = models.PositiveIntegerField()
    expiry_date = models.DateField()

    def __str__(self):
        return f"{self.name} ({self.barcode})"


class MedicineDemand(models.Model):
    customer_name = models.CharField(max_length=100)
    medicine_name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField(
        default=1, 
        help_text="Quantity demanded by customer"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Medicine Demand"
        verbose_name_plural = "Medicine Demands"

    def __str__(self):
        return f"{self.customer_name} - {self.medicine_name} ({self.quantity})"
    

