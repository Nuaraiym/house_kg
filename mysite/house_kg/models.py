from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField



class UserProfile(AbstractUser):
    username = models.CharField(unique=True)
    email = models.URLField(unique=True,null=True,blank=True)
    password = models.CharField(max_length=100,unique=True)
    phone_number = PhoneNumberField(max_length=100)
    ROLE_CHOICES = (
        ('admin','admin'),
        ('seller','seller'),
        ('buyer','buyer')
    )
    role = models.CharField(max_length=32,choices=ROLE_CHOICES)

class Property(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(max_length=100)
    PROPERTY_TYPE = (
        ('Одноэтажные','Одноэтажные'),
        ('Многоэтажные','Многоэтажные'),
        ('Малоэтажные','Малоэтажные')
    )
    property_type = models.CharField(max_length=32,choices=PROPERTY_TYPE)
    region = models.CharField(max_length=32,null=True,blank=True)
    city = models.CharField(max_length=64,null=True,blank=True)
    district = models.CharField(max_length=64,null=True,blank=True)
    address = models.CharField(max_length=64,null=True,blank=True)
    area = models.PositiveIntegerField()
    price = models.PositiveIntegerField()
    DESIGN_TYPE = (
        ('Панельные','Панельные'),
        ('Кирпичные','Кирпичные'),
        ('Монолитные','Монолитные')
    )
    design = models.CharField(max_length=32,choices=DESIGN_TYPE)
    rooms = models.IntegerField()
    floor = models.IntegerField()
    total_floors = models.PositiveIntegerField()
    condition = models.IntegerField(choices=[(i, str(i))for i in range(1,6)])
    images = models.ImageField(upload_to='images')
    documents = models.BooleanField()
    seller = models.ForeignKey(UserProfile,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)

class Images(models.Model):
    property = models.ForeignKey(Property,on_delete=models.CASCADE,related_name='properties')
    property_images = models.ForeignKey(Property,on_delete=models.CASCADE,related_name='property_images')
    house_images = models.ImageField(null=True,blank=True)

class Review(models.Model):
    author = models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='review_author')
    seller = models.ForeignKey(UserProfile,on_delete=models.CASCADE,related_name='review_seller')
    property = models.ForeignKey(Property,on_delete=models.CASCADE,related_name='review_property')
    rating = models.IntegerField(choices=[(i, str(i))for i in range(1,6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True,null=True,blank=True)


