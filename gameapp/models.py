from django.db import models

# Create your models here.

from django.utils import timezone

class CreateAccount(models.Model):
    userId=models.CharField(primary_key=True,max_length=15)
    password=models.CharField(max_length=10)
    name=models.CharField(max_length=45)
    gender=models.CharField(max_length=45)
    address=models.TextField()
    date=models.DateField(default=timezone.now)

class Contact(models.Model):
    name=models.CharField(max_length=45)
    email=models.EmailField(max_length=60)
    phone=models.CharField(max_length=13)
    gender=models.CharField(max_length=10)
    question=models.TextField()
    date=models.DateField(default=timezone.now)
    
class Feedback(models.Model):
    userId=models.CharField(max_length=15)
    name=models.CharField(max_length=45)
    gamename=models.CharField(max_length=60)
    rating=models.CharField(max_length=45)
    date=models.DateField(default=timezone.now)
    
    