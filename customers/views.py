
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from django.contrib.auth.decorators import login_required

from .models import Customer
from .forms import CustomerForm


@login_required
def customer_list(request):

    search = request.GET.get("search", "")

    customers = Customer.objects.all()

    if search:
        customers = customers.filter(
            Q(customer_code__icontains=search) |
            Q(customer_name__icontains=search) |
            Q(phone__icontains=search)
        )

    return render(
        request,
        "customers/customer_list.html",
        {
            "customers": customers,
            "search": search,
        }
    )


@login_required
def customer_create(request):

    if request.method == "POST":
        form = CustomerForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("customer_list")

    else:
        form = CustomerForm()

    return render(
        request,
        "customers/customer_form.html",
        {"form": form, "title": "Add Customer"}
    )


@login_required
def customer_update(request, pk):

    customer = get_object_or_404(Customer, pk=pk)

    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)

        if form.is_valid():
            form.save()
            return redirect("customer_list")

    else:
        form = CustomerForm(instance=customer)

    return render(
        request,
        "customers/customer_form.html",
        {"form": form, "title": "Edit Customer"}
    )
