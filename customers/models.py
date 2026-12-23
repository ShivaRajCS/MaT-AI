
from django.db import models


class Customer(models.Model):

    customer_code = models.CharField(
        max_length=20,
        unique=True
    )

    customer_name = models.CharField(max_length=200)

    contact_person = models.CharField(
        max_length=150,
        blank=True
    )

    phone = models.CharField(max_length=20)

    email = models.EmailField(blank=True)

    gst_number = models.CharField(
        max_length=15,
        blank=True
    )

    address = models.TextField(blank=True)

    city = models.CharField(max_length=100, blank=True)

    state = models.CharField(max_length=100, blank=True)

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["customer_name"]

    def __str__(self):
        return f"{self.customer_code} - {self.customer_name}"

