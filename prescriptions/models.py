from django.db import models



class Prescription(models.Model):
    doctor = models.ForeignKey('houspital.Doctor', on_delete=models.CASCADE)
    patient = models.ForeignKey('houspital.Patient', on_delete=models.CASCADE)
    appointment = models.ForeignKey('appointment.Appointment', on_delete=models.CASCADE, null=True, blank=True)

    date = models.DateField(auto_now_add=True)
    notes = models.TextField(blank=True, null=True) 


class PrescriptionItem(models.Model):
    prescription = models.ForeignKey(Prescription, on_delete=models.CASCADE, related_name="pitems")

    medicine_name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=100)       
    duration = models.CharField(max_length=50)       
    instructions = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.medicine_name

   