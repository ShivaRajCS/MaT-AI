
from django.db import models
from materials.models import Material


class Dispatch(models.Model):

    material = models.ForeignKey(
        Material,
        on_delete=models.PROTECT,
        related_name="dispatches"
    )

    dispatch_number = models.CharField(
        max_length=50,
        unique=True
    )

    dispatch_date = models.DateField()

    quantity = models.PositiveIntegerField()

    delivery_challan_number = models.CharField(
        max_length=100,
        blank=True
    )

    vehicle_number = models.CharField(
        max_length=30,
        blank=True
    )

    transporter_name = models.CharField(
        max_length=150,
        blank=True
    )

    lr_number = models.CharField(
        max_length=100,
        blank=True
    )

    remarks = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-dispatch_date", "-created_at"]

    def __str__(self):
        return f"{self.dispatch_number} - {self.material.material_code}"
