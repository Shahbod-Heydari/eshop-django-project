from django.urls import path
from . import views

urlpatterns = [
    path('',views.product_list),
    path('<int:product_id>',views.product_detail,name='product_detail'),
    path('<slug:product_slug>',views.product_detail_slug,name='product_detail_slug'),
]