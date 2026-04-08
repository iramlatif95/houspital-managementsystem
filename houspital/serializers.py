from rest_framework import serializers
from .models import Hospital, Doctor, Patient,Department


class HospitalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hospital
        fields = ['id', 'name', 'address', 'contact']

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ['id','name','description','created_at']


class DoctorSerializer(serializers.ModelSerializer):
    hospital_name = serializers.CharField(source='hospital.name', read_only=True)
    department_name=serializers.CharField(source='department.name',read_only=True)

    class Meta:
        model = Doctor
        fields = [
            'id', 'user', 'gender', 'age',
            'specialization', 'experience',
            'hospital', 'hospital_name',
            'address', 'contact','department_name',
        ]


class PatientSerializer(serializers.ModelSerializer):
    hospital_name = serializers.CharField(source='hospital.name', read_only=True)
    department_name = serializers.CharField(source='department.name',read_only = True)

    class Meta:
        model = Patient
        fields = [
            'id', 'user', 'gender', 'age', 'cnic',
            'medical_history', 'address', 'contact',
            'hospital', 'hospital_name','department_name',
        ]