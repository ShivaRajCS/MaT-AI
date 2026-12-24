from django.db import models
from projects.models import Project


class Material(models.Model):

    STATUS_CHOICES = [
        ("NEW", "New / Order Received"),
        ("PLANNING", "Planning"),
        ("IN_PRODUCTION", "In Production"),
        ("ON_HOLD", "On Hold"),
        ("INSPECTION", "Under Inspection"),
        ("READY", "Ready for Dispatch"),
        ("PARTIAL", "Partially Dispatched"),
        ("DISPATCHED", "Fully Dispatched"),
    ]

    HOLD_REASON_CHOICES = [
        ("DRAWING", "Customer Drawing Approval Pending"),
        ("RAW_MATERIAL", "Raw Material Unavailable"),
        ("PRODUCTION", "Production Delay"),
        ("MODIFICATION", "Design Modification"),
        ("INSPECTION", "Inspection Failure"),
        ("PAYMENT", "Payment / Commercial Hold"),
        ("CUSTOMER", "Customer Not Lifting Material"),
        ("DISPATCH", "Dispatch Arrangement Pending"),
        ("OTHER", "Other"),
    ]

    material_code = models.CharField(
        max_length=30,
        unique=True
    )

    project = models.ForeignKey(
        Project,
        on_delete=models.PROTECT,
        related_name="materials"
    )

    description = models.CharField(max_length=300)

    drawing_number = models.CharField(
        max_length=100,
        blank=True
    )

    drawing_revision = models.CharField(
        max_length=30,
        blank=True
    )

    ordered_quantity = models.PositiveIntegerField(default=1)

    completed_quantity = models.PositiveIntegerField(default=0)

    dispatched_quantity = models.PositiveIntegerField(default=0)

    unit_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    required_date = models.DateField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="NEW"
    )

    hold_reason = models.CharField(
        max_length=30,
        choices=HOLD_REASON_CHOICES,
        blank=True
    )

    remarks = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.material_code} - {self.description}"

    @property
    def pending_quantity(self):
        return self.ordered_quantity - self.completed_quantity

    @property
    def ready_quantity(self):
        return self.completed_quantity - self.dispatched_quantity

    @property
    def material_value(self):
        return self.ordered_quantity * self.unit_price
