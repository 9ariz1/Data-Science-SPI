from django.db import models

# Create your models here.

class Student(models.Model):
    rollno=models.IntegerField(primary_key=True)
    name=models.CharField(max_length=100)
    branch=models.CharField(max_length=100)
    fee=models.BigIntegerField()