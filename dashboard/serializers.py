from rest_framework import serializers


class DashboardSerializer(serializers.Serializer):
    role = serializers.CharField()

    total_appointments = serializers.IntegerField(required=False)
    today_appointments = serializers.IntegerField(required=False)
    completed_appointments = serializers.IntegerField(required=False)

    upcoming_appointments = serializers.IntegerField(required=False)
    pending_appointments = serializers.IntegerField(required=False)

    total_prescriptions = serializers.IntegerField(required=False)

    total_users = serializers.IntegerField(required=False)
    total_doctors = serializers.IntegerField(required=False)
    total_patients = serializers.IntegerField(required=False)
    total_receptionists = serializers.IntegerField(required=False)