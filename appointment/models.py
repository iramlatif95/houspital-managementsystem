

from django.db import models


class Doctorschedule(models.Model):
    doctor = models.ForeignKey('houspital.Doctor', on_delete=models.CASCADE, related_name="drschedule")
    day = models.CharField(max_length=10)
    start_time = models.TimeField()
    end_time = models.TimeField()


class Appointment(models.Model):
    doctor = models.ForeignKey('houspital.Doctor', on_delete=models.CASCADE)
    patient = models.ForeignKey('houspital.Patient', on_delete=models.CASCADE)

    day = models.CharField(max_length=10)
    start_time = models.TimeField()
    end_time = models.TimeField()

    STATUS_CHOICES = (
        ("pending", "pending"),
        ("confirmed", "confirmed"),
        ("cancel", "cancel"),
    )

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")