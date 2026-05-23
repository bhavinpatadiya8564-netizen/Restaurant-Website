# restaurant/models.py

from django.db import models


class Food(models.Model):

    name = models.CharField(max_length=100)

    price = models.IntegerField()

    image = models.ImageField(
        upload_to='food_images/'
    )

    description = models.TextField()

    def __str__(self):

        return self.name


class Booking(models.Model):

    name = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    date = models.DateField()

    time = models.TimeField()

    guests = models.IntegerField()

    def __str__(self):

        return self.name


class Order(models.Model):

    food = models.CharField(max_length=100)

    name = models.CharField(max_length=100)

    phone = models.CharField(max_length=15)

    quantity = models.IntegerField()

    payment_method = models.CharField(
        max_length=50
    )

    payment_status = models.CharField(

        max_length=20,

        default='Pending'

    )

    def __str__(self):

        return self.name

class Contact(models.Model):
    
    name = models.CharField(max_length=100)

    email = models.EmailField()

    message = models.TextField()

    def __str__(self):

        return self.name