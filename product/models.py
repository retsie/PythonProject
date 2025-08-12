from typing import Any

from django.contrib.auth.models import User
from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    quantity = models.IntegerField()
    sku = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)


class Images(models.Model):
    name=models.CharField(max_length=100)
    product=models.ForeignKey(Product,on_delete=models.CASCADE)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Logs(models.Model):
    name=models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    old_value = models.IntegerField(default=0)
    new_value = models.IntegerField(default=0)
    product_id=models.ForeignKey(Product,on_delete=models.CASCADE)








