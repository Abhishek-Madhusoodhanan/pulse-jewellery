from django.db import models

class Product(models.Model):   # 👈 our model is called Product
    name = models.CharField(max_length=200)       # e.g., "Gold Chain"
    category = models.CharField(max_length=100)   # e.g., "Gold", "Silver"
    description = models.TextField(blank=True)    # optional
    price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    def __str__(self):
        return self.name
