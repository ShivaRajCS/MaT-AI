
from django import forms
from .models import Material


class MaterialForm(forms.ModelForm):
    class Meta:
        model = Material

        fields = [
            "material_code",
            "project",
            "description",
            "drawing_number",
            "drawing_revision",
            "ordered_quantity",
            "completed_quantity",
            "dispatched_quantity",
            "unit_price",
            "required_date",
            "status",
            "hold_reason",
            "remarks",
        ]

        widgets = {
            "required_date": forms.DateInput(
                attrs={"type": "date"}
            ),
            "remarks": forms.Textarea(
                attrs={"rows": 3}
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        ordered = cleaned_data.get("ordered_quantity")
        completed = cleaned_data.get("completed_quantity")
        dispatched = cleaned_data.get("dispatched_quantity")

        if ordered is not None and completed is not None:
            if completed > ordered:
                self.add_error(
                    "completed_quantity",
                    "Completed quantity cannot exceed ordered quantity."
                )

        if completed is not None and dispatched is not None:
            if dispatched > completed:
                self.add_error(
                    "dispatched_quantity",
                    "Dispatched quantity cannot exceed completed quantity."
                )

        return cleaned_data

        