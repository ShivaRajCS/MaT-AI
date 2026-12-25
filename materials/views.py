
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Material
from .forms import MaterialForm


@login_required
def material_list(request):
    search = request.GET.get("search", "")

    materials = Material.objects.select_related(
        "project", "project__customer"
    ).all()

    if search:
        materials = materials.filter(
            Q(material_code__icontains=search)
            | Q(description__icontains=search)
            | Q(drawing_number__icontains=search)
            | Q(project__project_name__icontains=search)
        )

    return render(
        request,
        "materials/material_list.html",
        {
            "materials": materials,
            "search": search,
        },
    )


@login_required
def material_create(request):
    form = MaterialForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("material_list")

    return render(
        request,
        "materials/material_form.html",
        {
            "form": form,
            "title": "Register New Material",
        },
    )


@login_required
def material_update(request, pk):
    material = get_object_or_404(Material, pk=pk)

    form = MaterialForm(
        request.POST or None,
        instance=material,
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("material_list")

    return render(
        request,
        "materials/material_form.html",
        {
            "form": form,
            "title": "Update Material",
        },
    )

