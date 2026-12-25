
from django.contrib import admin
from .models import Dispatch


@admin.register(Dispatch)
class DispatchAdmin(admin.ModelAdmin):
    list_display = (
        "dispatch_number",
        "material",
        "dispatch_date",
        "quantity",
        "delivery_challan_number",
        "vehicle_number",
    )

    search_fields = (
        "dispatch_number",
        "material__material_code",
        "delivery_challan_number",
        "vehicle_number",
    )

    list_filter = ("dispatch_date",)
