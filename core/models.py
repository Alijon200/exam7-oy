from django.db import models

# Create your models here.
class Car(models.Model):
    name = models.CharField(max_length=50)
    brand = models.CharField(max_length=100)
    year = models.IntegerField()
    mileage = models.DecimalField(max_digits=10, decimal_places=2)
    engine_power = models.DecimalField(max_digits=10, decimal_places=2)
    price = models.DecimalField(max_digits=20, decimal_places=2)