from django.db.models import Sum
from .models import Invoice, InvoiceItem


class BillingService:

    @staticmethod
    def create_invoice(validated_data):

        return Invoice.objects.create(**validated_data)

    @staticmethod
    def add_items(invoice, items_data):

        items = [
            InvoiceItem(
                invoice=invoice,
                description=item.get("description"),
                amount=item.get("amount"),
            )
            for item in items_data
        ]


        InvoiceItem.objects.bulk_create(items)


        total = InvoiceItem.objects.filter(invoice=invoice).aggregate(
            total=Sum("amount")
        )["total"] or 0


        invoice.total_amount = total
        invoice.save()

        return invoice