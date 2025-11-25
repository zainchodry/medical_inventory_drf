from rest_framework.routers import DefaultRouter
from .views import CustomerViewSet, SaleViewSet

router = DefaultRouter()
router.register("customers", CustomerViewSet)
router.register("sales", SaleViewSet)

urlpatterns = router.urls
