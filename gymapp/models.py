from django.db import models

class Member(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    phone = models.CharField(max_length=10)
    email = models.EmailField()
    address = models.TextField()
    joining_date = models.DateField()
    membership_plan = models.CharField(max_length=50)