from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Hospital(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=300, blank=True, null=True)
    contact = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Department(models.Model):
    hospital = models.ForeignKey(Hospital,on_delete=models.CASCADE,related_name="departments")
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)




class Doctor(models.Model):
    hospital = models.ForeignKey(Hospital,on_delete=models.CASCADE,related_name='doctors')
    department=models.ForeignKey(Department,on_delete=models.SET_NULL,null=True,related_name='doctors')
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    GENDER_CHOICES = (
        ("male", "Male"),
        ("female", "Female"),
        ("other", "Other"),
    )
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    #gender = models.CharField(max_length=10)
    specialization = models.CharField(max_length=50)
    experience = models.IntegerField()
    age = models.IntegerField()
    address = models.CharField(max_length=300, blank=True, null=True)
    contact = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.user)


class Patient(models.Model):
    hospital = models.ForeignKey(Hospital,on_delete=models.CASCADE,related_name='patients')
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, related_name='patients')
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    GENDER_CHOICES = (
        ("male", "Male"),
        ("female", "Female"),
        ("other", "Other"),
    )
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    age = models.IntegerField()
    cnic = models.CharField(max_length=15, unique=True)
    medical_history = models.TextField(blank=True, null=True)
    address = models.CharField(max_length=300, blank=True, null=True)
    contact = models.CharField(max_length=50, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.user)

  