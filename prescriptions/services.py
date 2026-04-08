from .models import Prescription, PrescriptionItem


class PrescriptionService:

    @staticmethod
    def create_prescription(validated_data):
        return Prescription.objects.create(**validated_data)

    @staticmethod
    def add_medicines(prescription, items_data):

        items = [
            PrescriptionItem(
                prescription=prescription,
                medicine_name=item.get("medicine_name"),
                dosage=item.get("dosage"),
                duration=item.get("duration"),
                instructions=item.get("instructions"),
            )
            for item in items_data
        ]

        return PrescriptionItem.objects.bulk_create(items)