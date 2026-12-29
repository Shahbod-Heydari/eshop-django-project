from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.urls import reverse
from django.utils.text import slugify

# Create your models here.




class ProductCategory(models.Model):
    title = models.CharField(max_length=300, verbose_name="Product Category", db_index=True)
    url_title = models.CharField(max_length=300, verbose_name="Category in url", db_index=True)
    is_active = models.BooleanField(verbose_name="Active/Inactive")
    is_deleted = models.BooleanField(null=True, verbose_name="Deleted/Not Deleted")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Product Category"
        verbose_name_plural = "All Product Categories"

# class ProductInformation(models.Model):
#     color = models.CharField(max_length=100, null=True)
#     size = models.CharField(max_length=100, null=True)
#
#     def __str__(self):
#         return (
#             f"{self.color} | "
#             f"Size: {self.size} | "
#         )

class Product(models.Model):
    name = models.CharField(max_length=100)
    # catagory = models.ForeignKey(ProductCatagory, on_delete=models.CASCADE, null=True, related_name= "products_catagory")
    category = models.ManyToManyField(ProductCategory, related_name="product_categories", verbose_name="Categories")
    # information= models.OneToOneField(ProductInformation, on_delete=models.CASCADE, null=True, related_name= "Specific Information")
    # product_tags = models.ManyToManyField(ProductTags, related_name="products_tags")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Current Price")
    short_description = models.CharField(max_length=500, null=True, verbose_name="Short Description", db_index=True)
    description = models.TextField(null=True, verbose_name="Main Description", db_index=True)
    # rating = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(5)], null=True, verbose_name="Costumer Rating")
    is_active = models.BooleanField(default=False, verbose_name="Active/Inactive")
    is_deleted = models.BooleanField(null=True, verbose_name="Deleted/Not Deleted")
    color = models.CharField(max_length=100, null=True, verbose_name="Color")
    slug = models.SlugField(default="", null=False, db_index=True, max_length=200, unique=True)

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

    class Meta:
        verbose_name = "Product"
        verbose_name_plural = "All Products"


class ProductTags(models.Model):
    caption = models.CharField(max_length=100, db_index=True)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="product_tags", verbose_name="Product tag", null=True)

    def __str__(self):
        return (
            f"{self.caption} | "
        )

    class Meta:
        verbose_name = "Product Tag"
        verbose_name_plural = "All Product Tags"