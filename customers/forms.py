
from django import forms
from .models import Customer


class CustomerForm(forms.ModelForm):

    class Meta:
        model = Customer
        fields = [
            "customer_code",
            "customer_name",
            "contact_person",
            "phone",
            "email",
            "gst_number",
            "address",
            "city",
            "state",
            "is_active",
        ]

        widgets = {
            "address": forms.Textarea(attrs={"rows": 3}),
        }
