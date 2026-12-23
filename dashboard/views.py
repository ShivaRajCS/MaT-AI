
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count

from customers.models import Customer


@login_required
def dashboard_home(request):

    total_customers = Customer.objects.count()
    active_customers = Customer.objects.filter(
        is_active=True
    ).count()

    inactive_customers = Customer.objects.filter(
        is_active=False
    ).count()

    recent_customers = Customer.objects.order_by(
        "-created_at"
    )[:5]

    context = {
        "total_customers": total_customers,
        "active_customers": active_customers,
        "inactive_customers": inactive_customers,
        "recent_customers": recent_customers,
    }

    return render(request, "dashboard/dashboard.html", context)
