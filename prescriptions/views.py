
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response

from core.permissions import IsDoctor
from .models import Prescription
from .serializers import PrescriptionSerializer
from .services import PrescriptionService


class PrescriptionViewSet(ModelViewSet):

    queryset = Prescription.objects.select_related('doctor', 'patient')
    serializer_class = PrescriptionSerializer

    def get_permissions(self):
        if self.action in ["create", "update", "partial_update", "destroy"]:
            return [IsDoctor()]
        return [IsAuthenticated()]
    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        items_data = request.data.get("items", [])

        prescription = PrescriptionService.create_prescription(serializer.validated_data)
         
        

        if items_data:
            PrescriptionService.add_medicines(prescription, items_data)

        return Response(
            self.get_serializer(prescription).data,
            status=status.HTTP_201_CREATED
        )  
    

    