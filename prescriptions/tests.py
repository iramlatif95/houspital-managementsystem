from django.test import TestCase

# Create your tests here.
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from hospital.models import Hospital, Doctor, Patient
from appointment.models import Appointment
from .models import Prescription, PrescriptionItem

User = get_user_model()


class PrescriptionAPITest(APITestCase):

    def setUp(self):

        # Users
        self.doctor_user = User.objects.create_user(username="doctor", password="1234")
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


        self.prescription_data = {
            "doctor": self.doctor.id,
            "patient": self.patient.id,
            "notes": "Patient has fever",
            "items": [
                {
                    "medicine_name": "Paracetamol",
                    "dosage": "500mg",
                    "duration": "3 days",
                    "instructions": "After meal"
                },
                {
                    "medicine_name": "Vitamin C",
                    "dosage": "100mg",
                    "duration": "5 days",
                    "instructions": "Morning"
                }
            ]
        }


    def test_create_prescription_success(self):
        self.client.force_authenticate(user=self.doctor_user)

        response = self.client.post("/prescriptions/", self.prescription_data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Prescription.objects.count(), 1)


    def test_prescription_items_created(self):
        self.client.force_authenticate(user=self.doctor_user)

        response = self.client.post("/prescriptions/", self.prescription_data, format="json")

        prescription = Prescription.objects.first()

        self.assertEqual(PrescriptionItem.objects.filter(prescription=prescription).count(), 2)


    def test_unauthorized_access(self):
        response = self.client.post("/prescriptions/", self.prescription_data, format="json")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


    def test_patient_cannot_create_prescription(self):
        self.client.force_authenticate(user=self.patient_user)

        response = self.client.post("/prescriptions/", self.prescription_data, format="json")

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


    def test_response_contains_items(self):
        self.client.force_authenticate(user=self.doctor_user)

        response = self.client.post("/prescriptions/", self.prescription_data, format="json")

        self.assertIn("items", response.data)