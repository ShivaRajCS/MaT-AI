
from django.urls import path
from . import views

urlpatterns = [
    path("", views.dispatch_list, name="dispatch_list"),
    path("add/", views.dispatch_create, name="dispatch_create"),
    path(
        "material/<int:pk>/history/",
        views.material_dispatch_history,
        name="material_dispatch_history",
    ),
]
