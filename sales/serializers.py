from rest_framework import serializers
from .models import Customer, Sale, SaleItem
from inventory.serializers import BatchSerializer, MedicineSerializer


class CustomerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = "__all__"


class SaleItemSerializer(serializers.ModelSerializer):
    medicine_detail = MedicineSerializer(source="medicine", read_only=True)
    batch_detail = BatchSerializer(source="batch", read_only=True)

    class Meta:
        model = SaleItem
        fields = ["id", "medicine", "medicine_detail", "batch", "batch_detail", "quantity", "unit_price", "subtotal"]


class SaleSerializer(serializers.ModelSerializer):
    items = SaleItemSerializer(many=True)
    sold_by = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Sale
        fields = ["id", "customer", "sold_by", "total_amount", "created_at", "items"]

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        validated_data["sold_by"] = self.context["request"].user
        sale = Sale.objects.create(**validated_data)

        total = 0
        for item_data in items_data:
            sale_item = SaleItem.objects.create(sale=sale, **item_data)
            total += sale_item.subtotal

        sale.total_amount = total
        sale.save()
        return sale
