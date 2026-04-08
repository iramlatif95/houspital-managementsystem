
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from hospital.models import Hospital, Doctor, Patient
from appointment.models import Appointment
from prescriptions.models import Prescription

User = get_user_model()


class DashboardAPITest(APITestCase):

    def setUp(self):


        self.admin = User.objects.create_user(username="admin", password="1234", role="admin")
        self.doctor_user = User.objects.create_user(username="doctor", password="1234", role="doctor")
        self.patient_user = User.objects.create_user(username="patient", password="1234", role="patient")
        self.receptionist = User.objects.create_user(username="reception", password="1234", role="receptionist")


        self.hospital = Hospital.objects.create(name="City Hospital")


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

        # Appointment
        self.appointment = Appointment.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            day="monday",
            start_time="10:00:00",
            end_time="10:30:00",
            status="pending"
        )


        self.prescription = Prescription.objects.create(
            doctor=self.doctor,
            patient=self.patient,
            notes="Test prescription"
        )


    def test_doctor_dashboard(self):
        self.client.force_authenticate(user=self.doctor_user)

        response = self.client.get("/dashboard/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["data"]["role"], "doctor")


    def test_patient_dashboard(self):
        self.client.force_authenticate(user=self.patient_user)

        response = self.client.get("/dashboard/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["data"]["role"], "patient")


    def test_receptionist_dashboard(self):
        self.client.force_authenticate(user=self.receptionist)

        response = self.client.get("/dashboard/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["data"]["role"], "receptionist")


    def test_admin_dashboard(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.get("/dashboard/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["data"]["role"], "admin")


    def test_unauthorized_access(self):
        response = self.client.get("/dashboard/")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


    def test_dashboard_response_structure(self):
        self.client.force_authenticate(user=self.admin)

        response = self.client.get("/dashboard/")

        self.assertIn("message", response.data)
        self.assertIn("data", response.data)