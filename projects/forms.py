from django import forms
from .models import Project


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = [
            "project_code",
            "project_name",
            "customer",
            "po_number",
            "po_date",
            "start_date",
            "target_completion_date",
            "status",
            "project_manager",
            "remarks",
        ]

        widgets = {
            "po_date": forms.DateInput(attrs={"type": "date"}),
            "start_date": forms.DateInput(attrs={"type": "date"}),
            "target_completion_date": forms.DateInput(
                attrs={"type": "date"}
            ),
            "remarks": forms.Textarea(attrs={"rows": 3}),
        }
