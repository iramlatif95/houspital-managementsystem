from .models import Appointment, Doctorschedule


class AppointmentService:

    @staticmethod
    def book_appointment(data):

        doctor = data.get("doctor")
        day = data.get("day")
        start_time = data.get("start_time")
        end_time = data.get("end_time")

        is_available = Doctorschedule.objects.filter(
            doctor=doctor,
            day=day,
            start_time__lte=start_time,
            end_time__gte=end_time,
        ).exists()

        if not is_available:
            return {
                "success": False,
                "message": "Doctor not available at this time"
            }

        is_booked = Appointment.objects.filter(
            doctor=doctor,
            day=day,
            start_time=start_time,
            end_time=end_time
        ).exists()

        if is_booked:
            return {
                "success": False,
                "message": "this time slot is already booked"
            }

        return {"success": True}