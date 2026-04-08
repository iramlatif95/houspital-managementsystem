from .models import Doctor, Patient,Department


class DepartmentService:

    @staticmethod
    def validate_department(data):

        name = data.get("name")
        hospital = data.get("hospital")


        if Department.objects.filter(
            name=name,
            hospital=hospital
        ).exists():
            return {
                "success": False,
                "message": "Department already exists in this hospital"
            }

        return {"success": True}






class DoctorService:

    @staticmethod
    def validate_doctor(data):


        if data.get("experience", 0) < 0:
            return {
                "success": False,
                "message": "Experience cannot be negative"
            }

        user = data.get("user")
        hospital = data.get("hospital")
        department = data.get("department")


        if Doctor.objects.filter(
            user=user,
            hospital=hospital,
            department=department
        ).exists():
            return {
                "success": False,
                "message": "this doctor already exists in this hospital/department"
            }

        return {"success": True}





class PatientService:

    @staticmethod
    def validate_patient(data):

        user = data.get("user")
        hospital = data.get("hospital")
        cnic = data.get("cnic")


        if Patient.objects.filter(
            user=user,
            hospital=hospital,
            cnic=cnic
        ).exists():
            return {
                "success": False,
                "message": " this patient already exists"
            }

        return {"success": True}



    
