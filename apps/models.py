from django.db import models
from django.contrib.auth.models import AbstractUser



class Users(AbstractUser):
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120)
    username = models.CharField(max_length=20, unique=True)
    password = models.CharField(max_length=500)

    def __str__(self):
        return self.first_name