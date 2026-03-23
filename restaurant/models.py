from django.db import models
from django.core.validators import MaxValueValidator

# Create your models here.

class Booking(models.Model):
    name = models.CharField(max_length=255)
    no_of_guest = models.IntegerField(validators=[MaxValueValidator(6)])
    booking_date = models.DateField()

class MenuItem(models.Model):
    title = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    inventory = models.IntegerField(validators=[MaxValueValidator(5)])
    
    def get_item(self):
        return f'{self.title} : {str(self.price)}'