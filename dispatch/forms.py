from django import forms
from .models import Dispatch

class DispatchForm(forms.ModelForm):

    class Meta:
        model = Dispatch
        fields = [
            "material",
            "dispatch_number",
            "dispatch_date",
            "quantity",
            "delivery_challan_number",
            "vehicle_number",
            "transporter_name",
            "lr_number",
            "remarks",
        ]

        widgets = {
            "dispatch_date": forms.DateInput(
                attrs={"type": "date"}
            ),
            "remarks": forms.Textarea(
                attrs={"rows": 3}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["material"].queryset = (
            self.fields["material"].queryset
            .select_related("project", "project__customer")
            .order_by("material_code")
        )

        self.fields["material"].label_from_instance = (
            lambda material: (
                f"{material.material_code} - "
                f"{material.description} "
                f"(Ready: {material.ready_quantity})"
            )
        )

    def clean_quantity(self):
        quantity = self.cleaned_date.get("quantity")

        if quantity is not None and quantity <= 0:
            raise forms.ValidationError(
                "Dispatch quantity must be greater than zero."
            )

        return quantity