
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=Appointment)
def appointment_created(sender, instance, created, **kwargs):
    if created:
        send_appointment_email.delay(
            instance.patient.email,
            "your appointment is confirmed"
        )