from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.CharField(max_length=500, null=True)
    rating = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(5)], null=True)
    is_active = models.BooleanField(default=False)
    is_deleted = models.BooleanField(null=True)
    color = models.CharField(max_length=100, null=True)
    slug = models.SlugField(default="", null=False, db_index=True)

    # def get_absolute_url(self):
    #     return reverse('product_detail', args=[self.id])
    def get_absolute_url(self):
        return reverse('product_detail_slug', args=[self.slug])

    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super().save(*args,**kwargs)


    def __str__(self):
        return (
            f"{self.name} | "
            f"Price: {self.price} | "
            f"Rating: {self.rating} | "
            f"Active: {self.is_active} | "
            f"Deleted: {self.is_deleted}"
        )