
from django.db import models
from customers.models import Customer


class Project(models.Model):

    STATUS_CHOICES = [
        ("NEW", "New"),
        ("PLANNING", "Planning"),
        ("IN_PROGRESS", "In Progress"),
        ("ON_HOLD", "On Hold"),
        ("COMPLETED", "Completed"),
        ("CANCELLED", "Cancelled"),
    ]

    project_code = models.CharField(
        max_length=30,
        unique=True
    )

    project_name = models.CharField(max_length=200)

    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="projects"
    )

    po_number = models.CharField(max_length=100, blank=True)

    po_date = models.DateField(null=True, blank=True)

    start_date = models.DateField(null=True, blank=True)

    target_completion_date = models.DateField(
        null=True,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="NEW"
    )

    project_manager = models.CharField(
        max_length=150,
        blank=True
    )

    remarks = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.project_code} - {self.project_name}"

