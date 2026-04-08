from django.db import models




class Invoice(models.Model): # this we crete for the overalinfo like the patint,appoint and th toal bill
    STATUS_CHOICES = (
        ('pending', 'pending'),
        ('paid', 'paid'),
    )
    patient = models.ForeignKey('houspital.Patient', on_delete=models.CASCADE)
    appointment = models.ForeignKey('appointment.Appointment', on_delete=models.CASCADE, null=True, blank=True)
    prescription = models.ForeignKey('prescriptions.Prescription', on_delete=models.SET_NULL, null=True, blank=True)

    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)


    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    created_at = models.DateTimeField(auto_now_add=True)




class InvoiceItem(models.Model): # this we creat the eachitem detial the toal charge
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name="items")

    description = models.CharField(max_length=200)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.description