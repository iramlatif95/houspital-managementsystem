from rest_framework import serializers
from .models import Report


class ReportSerializer(serializers.ModelSerializer):

    patient_name = serializers.CharField(source='patient.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)

    class Meta:
        model = Report
        fields = [
            'id',
            'patient',
            'doctor',
            'appointment',
            'report_type',
            'file',
            'description',
            'created_at',
            'patient_name',
            'doctor_name'
        ]