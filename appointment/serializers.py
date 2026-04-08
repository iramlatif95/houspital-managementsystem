from rest_framework import serializers
from .models import Doctorschedule, Appointment


class DoctorScheduleSerializer(serializers.ModelSerializer):
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    houspital_name = serializers.CharField(source='doctor.houspital.name', read_only=True)

    class Meta:
        model = Doctorschedule
        fields = ['doctor', 'day', 'start_time', 'end_time', 'doctor_name', 'houspital_name']


class AppointmentSerializer(serializers.ModelSerializer):
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    patient_name = serializers.CharField(source='patient.name', read_only=True)
    houspital_name = serializers.CharField(source='doctor.houspital.name', read_only=True)

    class Meta:
        model = Appointment
        fields = [
            'doctor',
            'patient',
            'day',
            'start_time',
            'end_time',
            'status',
            'doctor_name',
            'patient_name',
            'houspital_name'
        ]