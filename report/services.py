from .models import Report


class ReportService:

    @staticmethod
    def create_report(validated_data):
        return Report.objects.create(**validated_data)


