

from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response

from .models import Report
from .serializers import ReportSerializer
from .services import ReportService
from core.permissions import IsDoctorOrPatientOrAdmin


class ReportViewSet(ModelViewSet):

    queryset = Report.objects.select_related('patient', 'doctor')
    serializer_class = ReportSerializer
    permission_classes = [IsDoctorOrPatientOrAdmin]

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        report = ReportService.create_report(serializer.validated_data)

        return Response(
            self.get_serializer(report).data,
            status=status.HTTP_201_CREATED
        )










