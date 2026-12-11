from django.urls import path
from . import dashboard_views as views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("<str:section>/", views.records, name="dashboard-records"),
    path("<str:section>/add/", views.record_form, name="dashboard-add"),
    path("<str:section>/<int:pk>/edit/", views.record_form, name="dashboard-edit"),
    path("<str:section>/<int:pk>/delete/", views.record_delete, name="dashboard-delete"),
]
