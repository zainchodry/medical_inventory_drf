from rest_framework import serializers
from .models import Supplier, Medicine, Batch, StockEntry, StockMove


class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = "__all__"


class MedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = "__all__"


class BatchSerializer(serializers.ModelSerializer):
    medicine_detail = MedicineSerializer(read_only=True)

    class Meta:
        model = Batch
        fields = ["id", "medicine", "medicine_detail", "batch_number", "expiry_date", "quantity"]


class StockEntrySerializer(serializers.ModelSerializer):
    added_by = serializers.StringRelatedField(read_only=True)
    batch_detail = BatchSerializer(source="batch", read_only=True)

    class Meta:
        model = StockEntry
        fields = [
            "id",
            "supplier",
            "medicine",
            "batch",
            "batch_detail",
            "quantity_added",
            "unit_price",
            "added_by",
            "added_at",
        ]

    def create(self, validated_data):
        validated_data["added_by"] = self.context["request"].user
        return super().create(validated_data)
