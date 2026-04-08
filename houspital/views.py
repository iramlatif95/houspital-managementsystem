from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Hospital, Doctor, Patient,Department
from .serializers import HospitalSerializer, DoctorSerializer, PatientSerializer,DepartmentSerializer
from .services import DoctorService, PatientService,DepartmentService
from core.permissions import IsAdmin
from core.permissions import IsAdmin, IsDoctorWithRestrictions, IsReceptionist,IsDoctor
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

class HospitalViewSet(ModelViewSet):
    @method_decorator(cache_page(60 * 5))
    queryset = Hospital.objects.all()
    serializer_class = HospitalSerializer
    permission_classes = [IsAdmin]




class DepartmentViewSet(ModelViewSet):
    @method_decorator(cache_page(60 * 5))
    queryset = Department.objects.select_related('hospital')
    serializer_class = DepartmentSerializer
    permission_classes = [IsAdmin]

    def get_queryset(self):
        return Department.objects.select_related('hospital')

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = DepartmentService.validate_department(serializer.validated_data)

        if not result["success"]:
            return Response(result, status=status.HTTP_400_BAD_REQUEST)

        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)



class DoctorViewSet(ModelViewSet):

    serializer_class = DoctorSerializer


    def get_permissions(self):
        if self.action == "create":
            return [IsAdmin() | IsReceptionist()]

        elif self.action in ["update", "partial_update"]:
            return [IsAdmin() | IsDoctorWithRestrictions()]

        elif self.action == "destroy":
            return [IsAdmin()]

        return [IsAdmin() | IsDoctor()]

    def get_queryset(self):
        return Doctor.objects.select_related('hospital', 'user')

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = DoctorService.validate_doctor(serializer.validated_data)

        if not result["success"]:
            return Response(result, status=status.HTTP_400_BAD_REQUEST)

        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


class PatientViewSet(ModelViewSet):

    serializer_class = PatientSerializer


    def get_permissions(self):
        if self.action == 'create':
            return [IsAdmin() | IsReceptionist()]

        elif self.action in ["update", "partial_update", "destroy"]:
            return [IsAdmin() | IsReceptionist()]

        return [IsAuthenticated()]


    def get_queryset(self):
        return Patient.objects.select_related('hospital', 'user')

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        result = PatientService.validate_patient(serializer.validated_data)

        if not result["success"]:
            return Response(result, status=status.HTTP_400_BAD_REQUEST)

        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)