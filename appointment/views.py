from django.shortcuts import render

from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response

from core.permissions import IsDoctorOrAdmin, IsReceptionist, IsPatient,IsAdmin
from .models import Doctorschedule, Appointment
from .serializers import DoctorScheduleSerializer, AppointmentSerializer
#from .permissions import IsDoctorOrAdmin
from .services import AppointmentService
from core.permissions import IsDoctorOrReceptionistForSchedule



class DoctorScheduleViewSet(ModelViewSet):

    queryset = Doctorschedule.objects.select_related('doctor')
    serializer_class = DoctorScheduleSerializer

    def get_permissions(self):
        if self.action in ["update","partial_update","destroy","create"]:
            return [IsDoctorOrReceptionistForSchedule()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(doctor=self.request.user.doctor)



class AppointmentViewSet(ModelViewSet):

    queryset = Appointment.objects.select_related('doctor', 'patient')
    serializer_class = AppointmentSerializer

    def get_permissions(self):
        if self.action == "create":
            return [IsReceptionist() | IsPatient()]

        elif self.action in ["update", "partial_update", "destroy"]:
            return [IsReceptionist() | IsAdmin()]

        return [IsAuthenticated()]
    def get_queryset(self):
        return Appointment.objects.select_related('doctor')

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = AppointmentService.book_appointment(serializer.validated_data)

        if not result["success"]:
            return Response(result, status=status.HTTP_400_BAD_REQUEST)

        self.perform_create(serializer)

        return Response(serializer.data, status=status.HTTP_201_CREATED)

    def perform_create(self, serializer):
        serializer.save()