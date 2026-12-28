from django.contrib import admin
from . import models
# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    # reedonly_fields = ['slug']
    prepopulated_fields = {
        'slug': ['name']
    }

    list_display = ['__str__', 'price','rating','is_active']
    list_filter = ['rating', 'is_active']
    list_editable = ['price','rating','is_active']

admin.site.register(models.Product, ProductAdmin)