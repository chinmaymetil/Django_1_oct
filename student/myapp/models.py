from django.db import models


# Create your models here.

class emp(models.Model):
    name=models.CharField(max_length=20)
    email=models.CharField(max_length=20)
    city=models.CharField(max_length=30)
    age=models.CharField(max_length=10, default='25')
