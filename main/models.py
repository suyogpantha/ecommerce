from django.db import models

# Create your models here
class contact(models.Model):
    name=models.CharField(max_length=10)
    email=models.EmailField()
    message=models.TextField()

class login(models.Model):
    username=models.CharField(max_length=10)
    password=models.CharField(max_length=8)
