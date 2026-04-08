from rest_framework.permissions import BasePermission, SAFE_METHODS
from userss.models import User



class IsDoctor(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == User.Roles.DOCTOR
        )


class IsDoctorWithRestrictions(BasePermission):


    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == User.Roles.DOCTOR
        )

    def has_object_permission(self, request, view, obj):

        if request.method in SAFE_METHODS:
            return True


        return (
            hasattr(obj, "doctor") and
            obj.doctor == request.user
        )



class IsPatient(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == User.Roles.PATIENT
        )

    def has_object_permission(self, request, view, obj):

        if request.method in SAFE_METHODS:
            return True

        return (
            hasattr(obj, "user") and
            obj.user == request.user
        )


class IsReceptionist(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == User.Roles.RECEPTIONIST
        )

    def has_object_permission(self, request, view, obj):

        return request.method in SAFE_METHODS



class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role == User.Roles.ADMIN
        )

    def has_object_permission(self, request, view, obj):
        return True



class IsDoctorOrAdmin(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role in [
                User.Roles.DOCTOR,
                User.Roles.ADMIN
            ]
        )

class IsDoctorOrReceptionistForSchedule(BasePermission):    #dr shededule

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            request.user.role in [
                User.Roles.DOCTOR,
                User.Roles.RECEPTIONIST
            ]
        )

    def has_object_permission(self, request, view, obj):


        if request.user.role == User.Roles.DOCTOR:
            return obj.doctor == request.user


        if request.user.role == User.Roles.RECEPTIONIST:
            return True

        return False

class IsDoctorOrPatientOrAdmin(BasePermission):    # report
    def has_permission(self, request, view):
        return request.user.is_autenticated
    def has_object_permission(self, request, view, obj):
        if request.role=='admin':
            return True
        if request.role=='doctor':
            return obj.doctor==request.user
        if request.role=='patient':
            return obj.patient==request.user
        return False



class IsInvoice(BasePermission):

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False


        if request.user.role == "admin":
            return True


        if request.user.role == "receptionist":
            return True


        if request.user.role == "patient":
            return view.action in ["list", "retrieve"]

        return False

    def has_object_permission(self, request, view, obj):

        if request.user.role == "admin":
            return True

        if request.user.role == "receptionist":
            return True

        if request.user.role == "patient":
            return obj.patient == request.user

        return False
