from django.db import models
# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=150)
    sku =  models.CharField(unique=True,max_length=50)  #sku code
    def __str__(self):
        return self.name

class Inventory(models.Model):
    product = models.OneToOneField(Product,on_delete=models.CASCADE, related_name='inventory')
    quantity = models.IntegerField()
    def __str__(self):
        return f'{self.product} - {self.quantity}'