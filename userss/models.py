
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    email = models.EmailField(unique=True)

    ROLE_CHOICES = (
        ('Doctor', 'Doctor'),
        ('Patient', 'Patient'),
        ('Receptionist', 'Receptionist'),
        ('Admin', 'Admin'),
    )

    role = models.CharField(max_length=50, choices=ROLE_CHOICES, default='Patient')
    created_at = models.DateTimeField(auto_now_add=True)
    is_verified = models.BooleanField(default=False)
# Create your models here.