from django.test import TestCase

# Create your tests here.
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from datetime import time

from hospital.models import Hospital, Doctor, Patient
from .models import Doctorschedule, Appointment

User = get_user_model()


class AppointmentAPITest(APITestCase):

    def setUp(self):

        # Users
        self.doctor_user = User.objects.create_user(username="doc", password="1234")
        self.patient_user = User.objects.create_user(username="patient", password="1234")

        # Hospital
        self.hospital = Hospital.objects.create(name="City Hospital")

        # Doctor
        self.doctor = Doctor.objects.create(
            user=self.doctor_user,
            hospital=self.hospital,
            gender="male",
            specialization="Cardiology",
            experience=5,
            age=40
        )

        # Patient
        self.patient = Patient.objects.create(
            user=self.patient_user,
            hospital=self.hospital,
            gender="male",
            age=25,
            cnic="12345-6789012-3"
        )

        # Schedule (doctor available time)
        self.schedule = Doctorschedule.objects.create(
            doctor=self.doctor,
            day="monday",
            start_time=time(9, 0),
            end_time=time(17, 0)
        )

        # Appointment data
        self.appointment_data = {
            "doctor": self.doctor.id,
            "patient": self.patient.id,
            "day": "monday",
            "start_time": "10:00:00",
            "end_time": "10:30:00",
            "status": "pending"
        }


    def test_create_appointment_success(self):
        self.client.force_authenticate(user=self.patient_user)

        response = self.client.post("/appointments/", self.appointment_data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


    def test_doctor_not_available(self):
        self.client.force_authenticate(user=self.patient_user)

        data = self.appointment_data.copy()
        data["start_time"] = "20:00:00"
        data["end_time"] = "21:00:00"

        response = self.client.post("/appointments/", data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data["message"], "Doctor not available at this time")


    def test_double_booking(self):
        self.client.force_authenticate(user=self.patient_user)


        self.client.post("/appointments/", self.appointment_data)


        response = self.client.post("/appointments/", self.appointment_data)

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(response.data["message"], "this time slot is already booked")


    def test_unauthorized_access(self):
        response = self.client.post("/appointments/", self.appointment_data)

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)