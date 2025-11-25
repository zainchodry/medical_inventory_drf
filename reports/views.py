from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions
from django.utils import timezone
from datetime import timedelta
from inventory.models import Medicine, Batch
from sales.models import Sale, SaleItem
from inventory.serializers import BatchSerializer, MedicineSerializer
from sales.serializers import SaleSerializer

class LowStockReport(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        medicines = Medicine.objects.all()
        low_stock = []

        for med in medicines:
            total_qty = sum(batch.quantity for batch in med.batches.all())
            if total_qty <= med.reorder_level:
                low_stock.append({
                    "medicine": MedicineSerializer(med).data,
                    "total_stock": total_qty,
                    "reorder_level": med.reorder_level,
                })

        return Response(low_stock)


class ExpiredMedicinesReport(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        today = timezone.now().date()
        expired = Batch.objects.filter(expiry_date__lt=today)
        data = BatchSerializer(expired, many=True).data
        return Response(data)


class ExpiringSoonReport(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        today = timezone.now().date()
        next_30_days = today + timedelta(days=30)
        expiring_soon = Batch.objects.filter(expiry_date__range=[today, next_30_days])
        return Response(BatchSerializer(expiring_soon, many=True).data)


class StockSummaryReport(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        summary = []

        for med in Medicine.objects.all():
            batches = med.batches.all()
            total_qty = sum(b.quantity for b in batches)

            summary.append({
                "medicine": MedicineSerializer(med).data,
                "total_stock": total_qty,
                "batch_count": batches.count(),
            })

        return Response(summary)


class SalesReport(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        start = request.query_params.get("start")
        end = request.query_params.get("end")

        if not start or not end:
            return Response({"error": "start and end dates are required"}, status=400)

        sales = Sale.objects.filter(created_at__range=[start, end])
        return Response(SaleSerializer(sales, many=True).data)


class ProfitReport(APIView):
    """
    Profit = Sales Price − Purchase Price
    """

    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        items = SaleItem.objects.all()
        report = []

        for item in items:
            # purchase price = unit_price from stock entry
            # For simplicity, assuming unit_price represents cost price
            cost_price = item.unit_price
            sale_price = item.unit_price  # Future enhancement: selling price field

            profit = (sale_price - cost_price) * item.quantity

            report.append({
                "medicine": item.medicine.name,
                "quantity_sold": item.quantity,
                "profit": profit,
            })

        return Response(report)
