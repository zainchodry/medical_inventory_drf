from rest_framework.routers import DefaultRouter
from .views import (
    SupplierViewSet,
    MedicineViewSet,
    BatchViewSet,
    StockEntryViewSet,
)

router = DefaultRouter()
router.register("suppliers", SupplierViewSet)
router.register("medicines", MedicineViewSet)
router.register("batches", BatchViewSet)
router.register("stock-entry", StockEntryViewSet)

urlpatterns = router.urls
