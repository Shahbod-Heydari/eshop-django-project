from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    rating = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(5)], null=True)
    is_active = models.BooleanField(default=False)
    is_deleted = models.BooleanField(null=True)
    color = models.CharField(max_length=100, null=True)

    def __str__(self):
        return (
            f"{self.name} | "
            f"Price: {self.price} | "
            f"Rating: {self.rating} | "
            f"Active: {self.is_active} | "
            f"Deleted: {self.is_deleted}"
        )