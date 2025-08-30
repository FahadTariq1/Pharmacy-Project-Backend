from django.db import models
from django.utils import timezone

class Customer(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, unique=True)
    bill = models.IntegerField()
    medicines = models.JSONField(
        blank=True, 
        default=dict, 
        help_text="Object of medicines with quantity, price, etc."
    )
    date = models.DateField(default=timezone.now)  # today's date by default

    def __str__(self):
        return f"{self.name}"
