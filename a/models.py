from django.db import models
from django.contrib.auth.models import User






class Category(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name


class Party(models.Model):
    title = models.CharField()
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.PROTECT)
    location = models.CharField(max_length=255)
    price = models.IntegerField()
    total_tickets = models.IntegerField()

    def __str__(self):
        return self.title



class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    party = models.ForeignKey(Party, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)


    def __str__(self):
        return self.user.username
