from django.core.exceptions import ValidationError
from django.db import transaction

from materials.models import Material
from .models import Dispatch


@transaction.atomic
def create_dispatch(dispatch_data):
    """
    Create a dispatch safely and update the material's
    dispatched quantity within the same database transaction.
    """

    dispatch_data = dispatch_data.copy()

    selected_material = dispatch_data.pop("material")

    # Lock the material row to prevent simultaneous over-dispatch.
    material = (
        Material.objects
        .select_for_update()
        .get(pk=selected_material.pk)
    )

    quantity = dispatch_data.get("quantity")


    if not quantity or quantity <= 0:
        raise ValidationError(
            "Dispatch quantity must be greater than zero."
        )

    available_quantity = material.ready_quantity

    if quantity > available_quantity:
        raise ValidationError(
            f"Cannot dispatch {quantity} units. "
            f"Only {available_quantity} units are ready for dispatch."
        )

    # Create the dispatch record.
    dispatch = Dispatch.objects.create(
        material=material,
        **dispatch_data
    )

    # Update the material's dispatched quantity.
    material.dispatched_quantity += quantity

    # Update status based on total dispatched quantity
    if material.dispatched_quantity >= material.ordered_quantity:
        material.status = "DISPATCHED"
    elif material.dispatched_quantity > 0:
        material.status = "PARTIAL"

    material.save(
        update_fields=[
            "dispatched_quantity",
            "status",
            "update_at",
        ]
    )
    return dispatch

 
