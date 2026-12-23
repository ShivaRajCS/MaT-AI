
from django.contrib import admin
from .models import Project


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        "project_code",
        "project_name",
        "customer",
        "po_number",
        "status",
        "target_completion_date",
    )

    search_fields = (
        "project_code",
        "project_name",
        "customer__customer_name",
        "po_number",
    )

    list_filter = ("status", "customer")

    readonly_fields = ("created_at", "updated_at")

