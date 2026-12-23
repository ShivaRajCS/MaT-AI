
from django.contrib import admin
from .models import Customer


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):

    list_display = (
        "customer_code",
        "customer_name",
        "contact_person",
        "phone",
        "city",
        "is_active",
    )

    search_fields = (
        "customer_code",
        "customer_name",
        "contact_person",
        "phone",
        "gst_number",
    )

    list_filter = ("is_active", "state")

    readonly_fields = ("created_at", "updated_at")
