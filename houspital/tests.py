from django.test import TestCase

# Create your tests here.
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase
from rest_framework import status

from .models import Hospital, Department, Doctor, Patient

User = get_user_model()


class HospitalAPITest(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(username="admin", password="admin123")

        self.hospital_data = {
            "name": "City Hospital",
            "address": "Main Road",
            "contact": "12345"
        }

    def test_create_hospital(self):
        self.client.force_authenticate(user=self.admin)
        response = self.client.post("/hospitals/", self.hospital_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)


class DepartmentAPITest(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(username="admin", password="admin123")

        self.hospital = Hospital.objects.create(
            name="City Hospital",
            address="Main Road"
        )

        self.department_data = {
            "name": "Cardiology",
            "hospital": self.hospital.id,
            "description": "Heart department"
        }

    def test_create_department(self):
        self.client.force_authenticate(user=self.admin)
        response = self.client.post("/departments/", self.department_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_duplicate_department(self):
        self.client.force_authenticate(user=self.admin)

        Department.objects.create(
            name="Cardiology",
            hospital=self.hospital
        )

        response = self.client.post("/departments/", self.department_data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class DoctorAPITest(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(username="admin", password="admin123")
        self.doctor_user = User.objects.create_user(username="doc", password="doc123")

        self.hospital = Hospital.objects.create(name="City Hospital")
        self.department = Department.objects.create(name="Cardiology", hospital=self.hospital)

        self.doctor_data = {
            "user": self.doctor_user.id,
            "hospital": self.hospital.id,
            "department": self.department.id,
            "gender": "male",
            "specialization": "Heart",
            "experience": 5,
            "age": 40,
            "address": "Street 1",
            "contact": "99999"
        }

    def test_create_doctor(self):
        self.client.force_authenticate(user=self.admin)
        response = self.client.post("/doctors/", self.doctor_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_duplicate_doctor(self):
        self.client.force_authenticate(user=self.admin)

        Doctor.objects.create(
            user=self.doctor_user,
            hospital=self.hospital,
            department=self.department,
            gender="male",
            specialization="Heart",
            experience=5,
            age=40
        )

        response = self.client.post("/doctors/", self.doctor_data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class PatientAPITest(APITestCase):

    def setUp(self):
        self.admin = User.objects.create_user(username="admin", password="admin123")
        self.patient_user = User.objects.create_user(username="patient", password="pass123")

        self.hospital = Hospital.objects.create(name="City Hospital")

        self.patient_data = {
            "user": self.patient_user.id,
            "hospital": self.hospital.id,
            "gender": "male",
            "age": 50,
            "cnic": "12345-6789012-3",
            "medical_history": "none",
            "address": "ABC Street",
            "contact": "11111"
        }

    def test_create_patient(self):
        self.client.force_authenticate(user=self.admin)
        response = self.client.post("/patients/", self.patient_data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_duplicate_patient(self):
        self.client.force_authenticate(user=self.admin)

        Patient.objects.create(
            user=self.patient_user,
            hospital=self.hospital,
            gender="male",
            age=25,
            cnic="12345-6789012-3"
        )

        response = self.client.post("/patients/", self.patient_data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)