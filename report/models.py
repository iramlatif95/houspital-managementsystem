
from django.db import models


class Report(models.Model):
    patient = models.ForeignKey('houspital.Patient', on_delete=models.CASCADE)
    doctor = models.ForeignKey('houspital.Doctor', on_delete=models.CASCADE)
    appointment = models.ForeignKey('appointment.Appointment', on_delete=models.CASCADE, null=True, blank=True)

    report_type = models.CharField(max_length=100)
    file = models.FileField(upload_to='reports/')

    description = models.TextField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

