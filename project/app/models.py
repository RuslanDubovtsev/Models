from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _

# Create your models here.


class User(AbstractUser):
    email = models.EmailField(_("email address"))

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField(null=True)
    phone_number = models.CharField(max_length=100)
    created_add = models.DateTimeField(auto_now_add=True)


class Rubric(models.Model):
    rubric_title = models.CharField(max_length=100)


class Product(models.Model):
    title = models.CharField(max_length=500)
    stock = models.PositiveIntegerField()
    description = models.TextField()
    price = models.IntegerField()
    photo = models.URLField(max_length=100000000000, blank=True, null=True)
    created_add = models.DateTimeField(auto_now_add=True)
    rubric = models.ForeignKey(Rubric, on_delete=models.PROTECT)


class Order(models.Model):
    CHOICE = [
        ("NEW", "new order"),
        ("PROCESSING", "in process"),
        ("DELIVERED", "delivered"),
        ("CANCELED", "canceled")
    ]
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(choices=CHOICE, blank=True)
    profile = models.ForeignKey(Profile, on_delete=models.PROTECT)


class OrderProduct(models.Model):
    order = models.ManyToManyField(Order)
    product = models.ManyToManyField(Product)
    quantity = models.PositiveIntegerField()

    class OrderProduct(models.Model):
        order = models.ManyToManyField(Order)
        product = models.ManyToManyField(Product)
        quantity = models.PositiveIntegerField()
