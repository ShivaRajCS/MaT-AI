from django.contrib import admin
from .models import Material


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):

    list_display = (
        "material_code",
        "description",
        "project",
        "ordered_quantity",
        "completed_quantity",
        "dispatched_quantity",
        "status",
        "required_date",
    )

    search_fields = (
        "material_code",
        "description",
        "drawing_number",
        "project__project_name",
    )

    list_filter = (
        "status",
        "hold_reason",
        "required_date",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )
