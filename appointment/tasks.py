from django.core.mail import send_mail
from twilio.rest import Client
from celery import shared_task
from django.conf import settings


@shared_task
def send_appointment_email(email, message):
    send_mail(
        subject="Your appointment is confirmed",
        message=message,
        from_email="iramlatif32@gmail.com",
        recipient_list=[email],
        fail_silently=False,
    )


@shared_task
def send_sms(phone, message):
    client = Client(settings.TWILIO_SID, settings.TWILIO_AUTH_TOKEN)

    client.messages.create(
        body=message,
        from_=settings.TWILIO_PHONE,
        to=phone
    )