from django.contrib import admin
from .models import Supplier, Medicine, Batch, StockEntry, StockMove

admin.site.register(Supplier)
admin.site.register(Medicine)
admin.site.register(Batch)
admin.site.register(StockEntry)
admin.site.register(StockMove)
