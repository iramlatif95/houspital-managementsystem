from django.shortcuts import render

# Create your views here.
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .serializers import DashboardSerializer
from .services import DashboardService


class DashboardViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]
    http_method_names = ['get']  #because we only get the data in dashbrd

    def list(self, request):
        user = request.user

        data = DashboardService.get_data(user)

        serializer = DashboardSerializer(data)

        return Response({
            "message": "dashboard fetched successfully",
            "data": serializer.data
        })