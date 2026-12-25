from django.urls import path
from . import views

urlpatterns = [
    path("", views.material_list, name="material_list"),
    path("add/", views.material_create, name="material_create"),
    path("<int:pk>/edit/", views.material_update, name="material_update"),
]
