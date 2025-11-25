from django.db import models
from django.conf import settings


class Supplier(models.Model):
    name = models.CharField(max_length=255)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=30, blank=True, null=True)
    address = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name


class Medicine(models.Model):
    name = models.CharField(max_length=255)
    generic_name = models.CharField(max_length=255, blank=True, null=True)
    manufacturer = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    unit = models.CharField(max_length=50, default="tablet")  # tablet, syrup, vial, ampoule
    reorder_level = models.PositiveIntegerField(default=10)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Batch(models.Model):
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE, related_name="batches")
    batch_number = models.CharField(max_length=100)
    expiry_date = models.DateField()
    quantity = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.medicine.name} | {self.batch_number}"


class StockEntry(models.Model):
    supplier = models.ForeignKey(Supplier, on_delete=models.CASCADE, related_name="stock_entries")
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
    quantity_added = models.PositiveIntegerField()
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)

    added_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    added_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Auto-increase batch quantity
        self.batch.quantity += self.quantity_added
        self.batch.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"+{self.quantity_added} | {self.medicine.name}"


class StockMove(models.Model):
    MOVE_TYPES = (
        ("ADD", "Addition"),
        ("REMOVE", "Removal"),
    )

    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    batch = models.ForeignKey(Batch, on_delete=models.CASCADE)
    move_type = models.CharField(max_length=10, choices=MOVE_TYPES)
    quantity = models.PositiveIntegerField()
    reason = models.CharField(max_length=255, blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Auto-update stock
        if self.move_type == "ADD":
            self.batch.quantity += self.quantity
        else:
            self.batch.quantity -= self.quantity

        self.batch.save()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.move_type} | {self.medicine.name} | {self.quantity}"
