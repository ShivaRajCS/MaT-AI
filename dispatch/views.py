from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError


from .models import Dispatch
from .forms import DispatchForm
from .services import create_dispatch
from materials.models import Material


@login_required
def dispatch_list(request):
    dispatches = Dispatch.objects.select_related(
        "material",
        "material__project",
        "material__project__customer",
    ).all()

    return render(
        request,
        "dispatch/dispatch_list.html",
        {"dispatches": dispatches},

    )

@login_required
def dispatch_create(request):
    form = DispatchForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        try:
            create_dispatch(form.cleaned_data)
            return redirect("dispatch_list")

        except ValidationError as error:
            form.add.error(None, error)

    return render(
        request,
        "dispatch/dispatch_form.html",
        {

            "form": form,
            "title": "Register New Dispatch",
        },
    )

@login_required
def material_dispatch_history(request, pk):
    material = get_object_or_404(
        Material.objects.select_related("project", "project__customer"),
        pk=pk,
    )

    dispatches = material.dispatches.all()

    return render(
        request,
        "dispatch/material_dispatch_history.html",
        {
            "material": material,
            "dispatches": dispatches,
        },
    )