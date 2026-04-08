
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from hospital.models import Hospital, Doctor, Patient

from .models import Invoice, InvoiceItem

User = get_user_model()


class InvoiceAPITest(APITestCase):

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


        self.patient = Patient.objects.create(
            user=self.patient_user,
            hospital=self.hospital,
            gender="male",
            age=25,
            cnic="12345-6789012-3"
        )


        self.invoice_data = {
            "patient": self.patient.id,
            "appointment": None,
            "prescription": None,
            "items": [
                {
                    "description": "Consultation Fee",
                    "amount": "500"
                },
                {
                    "description": "Lab Test",
                    "amount": "1500"
                }
            ]
        }


    def test_create_invoice_success(self):
        self.client.force_authenticate(user=self.doctor_user)

        response = self.client.post("/invoices/", self.invoice_data, format="json")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Invoice.objects.count(), 1)


    def test_invoice_items_created(self):
        self.client.force_authenticate(user=self.doctor_user)

        response = self.client.post("/invoices/", self.invoice_data, format="json")

        invoice = Invoice.objects.first()

        self.assertEqual(InvoiceItem.objects.filter(invoice=invoice).count(), 2)


    def test_total_amount_calculated_correctly(self):
        self.client.force_authenticate(user=self.doctor_user)

        self.client.post("/invoices/", self.invoice_data, format="json")

        invoice = Invoice.objects.first()

        self.assertEqual(float(invoice.total_amount), 2000.0)


    def test_unauthorized_access(self):
        response = self.client.post("/invoices/", self.invoice_data, format="json")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


    def test_patient_cannot_create_invoice(self):
        self.client.force_authenticate(user=self.patient_user)

        response = self.client.post("/invoices/", self.invoice_data, format="json")

        self.assertIn(response.status_code, [
            status.HTTP_403_FORBIDDEN,
            status.HTTP_401_UNAUTHORIZED
        ])


    def test_invoice_data_saved_correctly(self):
        self.client.force_authenticate(user=self.doctor_user)

        self.client.post("/invoices/", self.invoice_data, format="json")

        invoice = Invoice.objects.first()

        self.assertEqual(invoice.patient, self.patient)
        self.assertEqual(invoice.status, "pending")