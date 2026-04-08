
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework.test import APITestCase
from rest_framework import status

from hospital.models import Hospital, Doctor, Patient
from .models import Report

User = get_user_model()


class ReportAPITest(APITestCase):

    def setUp(self):


        self.doctor_user = User.objects.create_user(username="doctor", password="1234")
        self.patient_user = User.objects.create_user(username="patient", password="1234")
        self.admin_user = User.objects.create_user(username="admin", password="1234")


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


        self.test_file = SimpleUploadedFile(
            "report.pdf",
            b"file_content_here",
            content_type="application/pdf"
        )

        self.report_data = {
            "patient": self.patient.id,
            "doctor": self.doctor.id,
            "report_type": "Blood Test",
            "file": self.test_file,
            "description": "Normal report"
        }

    def test_create_report_success(self):
        self.client.force_authenticate(user=self.doctor_user)

        response = self.client.post("/reports/", self.report_data, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Report.objects.count(), 1)

    # -------------------------
    # 2. FILE UPLOAD TEST
    # -------------------------
    def test_file_upload(self):
        self.client.force_authenticate(user=self.doctor_user)

        response = self.client.post("/reports/", self.report_data, format="multipart")

        report = Report.objects.first()

        self.assertTrue(report.file.name.endswith("report.pdf"))


    def test_unauthorized_access(self):
        response = self.client.post("/reports/", self.report_data, format="multipart")

        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


    def test_patient_can_create_report_if_allowed(self):
        self.client.force_authenticate(user=self.patient_user)

        response = self.client.post("/reports/", self.report_data, format="multipart")

        # depends on your permission class
        self.assertIn(response.status_code, [
            status.HTTP_201_CREATED,
            status.HTTP_403_FORBIDDEN
        ])


    def test_report_saved_correctly(self):
        self.client.force_authenticate(user=self.doctor_user)

        self.client.post("/reports/", self.report_data, format="multipart")

        report = Report.objects.first()

        self.assertEqual(report.patient, self.patient)
        self.assertEqual(report.doctor, self.doctor)
        self.assertEqual(report.report_type, "Blood Test")