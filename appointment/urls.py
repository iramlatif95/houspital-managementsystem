from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import DoctorScheduleViewSet, AppointmentViewSet


router = DefaultRouter()

router.register(r'doctor-schedules', DoctorScheduleViewSet, basename='doctor-schedules')
router.register(r'appointments', AppointmentViewSet, basename='appointments')


urlpatterns = [
    path('', include(router.urls)),
]