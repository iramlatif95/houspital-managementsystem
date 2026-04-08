from django.utils import timezone
from appointment.models import Appointment
from prescriptions.models import Prescription
from userss.models import User


class DashboardService:

    @staticmethod
    def get_data(user):
        role = user.role
        today = timezone.now().date()

        if role == "doctor":
            appointments = Appointment.objects.filter(doctor=user)

            return {
                "role": "doctor",
                "total_appointments": appointments.count(),
                "today_appointments": appointments.filter(date=today).count(),
                "completed_appointments": appointments.filter(status="completed").count(),
                "total_prescriptions": Prescription.objects.filter(doctor=user).count(),
            }

        elif role == "patient":
            appointments = Appointment.objects.filter(patient=user)

            return {
                "role": "patient",
                "total_appointments": appointments.count(),
                "upcoming_appointments": appointments.filter(status="pending").count(),
                "completed_appointments": appointments.filter(status="completed").count(),
                "total_prescriptions": Prescription.objects.filter(patient=user).count(),
            }

        elif role == "receptionist":
            appointments = Appointment.objects.all()

            return {
                "role": "receptionist",
                "total_appointments": appointments.count(),
                "today_appointments": appointments.filter(date=today).count(),
                "pending_appointments": appointments.filter(status="pending").count(),
            }

        elif role == "admin":
            return {
                "role": "admin",
                "total_users": User.objects.count(),
                "total_doctors": User.objects.filter(role="doctor").count(),
                "total_patients": User.objects.filter(role="patient").count(),
                "total_receptionists": User.objects.filter(role="receptionist").count(),
                "total_appointments": Appointment.objects.count(),
            }

        return {"error": "Invalid role"}