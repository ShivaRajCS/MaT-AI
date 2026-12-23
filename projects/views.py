from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Q

from .models import Project
from .forms import ProjectForm


@login_required
def project_list(request):
    search = request.GET.get("search", "")

    projects = Project.objects.select_related("customer").all()

    if search:
        projects = projects.filter(
            Q(project_code__icontains=search)
            | Q(project_name__icontains=search)
            | Q(customer__customer_name__icontains=search)
        )

    return render(
        request,
        "projects/project_list.html",
        {"projects": projects, "search": search},
    )


@login_required
def project_create(request):
    form = ProjectForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("project_list")

    return render(
        request,
        "projects/project_form.html",
        {"form": form, "title": "Add New Project"},
    )


@login_required
def project_update(request, pk):
    project = get_object_or_404(Project, pk=pk)
    form = ProjectForm(request.POST or None, instance=project)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("project_list")

    return render(
        request,
        "projects/project_form.html",
        {"form": form, "title": "Edit Project"},
    )
