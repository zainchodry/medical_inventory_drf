from django.urls import path
from .views import (
    LowStockReport,
    ExpiredMedicinesReport,
    ExpiringSoonReport,
    StockSummaryReport,
    SalesReport,
    ProfitReport,
)

urlpatterns = [
    path("low-stock/", LowStockReport.as_view(), name="low-stock"),
    path("expired/", ExpiredMedicinesReport.as_view(), name="expired"),
    path("expiring-soon/", ExpiringSoonReport.as_view(), name="expiring-soon"),
    path("stock-summary/", StockSummaryReport.as_view(), name="stock-summary"),
    path("sales-report/", SalesReport.as_view(), name="sales-report"),
    path("profit-report/", ProfitReport.as_view(), name="profit-report"),
]
