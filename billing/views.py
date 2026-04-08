
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.response import Response

from core.permissions import IsInvoice
from .models import Invoice
from .serializers import InvoiceSerializer
from .services import BillingService


class InvoiceViewSet(ModelViewSet):

    queryset = Invoice.objects.select_related('patient')
    serializer_class = InvoiceSerializer
    permission_classes = [IsInvoice]

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        invoice = BillingService.create_invoice(serializer.validated_data)

        items_data = request.data.get("items", [])

        if items_data:
            BillingService.add_items(invoice, items_data)

        return Response(
            self.get_serializer(invoice).data,
            status=status.HTTP_201_CREATED
        )