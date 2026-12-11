from django.contrib.admin.views.decorators import staff_member_required
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from .models import Department, Employee, Project, Task, Client
from .forms import DepartmentForm, EmployeeForm, ProjectForm, TaskForm, ClientForm

REGISTRY = {
    "departments": {"model": Department, "form": DepartmentForm, "title": "Відділи", "singular": "відділ", "columns": [("Назва", "name"), ("Локація", "location"), ("Створено", "created_at")]},
    "employees": {"model": Employee, "form": EmployeeForm, "title": "Працівники", "singular": "працівника", "columns": [("ПІБ", "__str__"), ("Посада", "position"), ("Відділ", "department"), ("Email", "email")]},
    "projects": {"model": Project, "form": ProjectForm, "title": "Проєкти", "singular": "проєкт", "columns": [("Назва", "name"), ("Статус", "get_status_display"), ("Початок", "start_date"), ("Завершення", "end_date")]},
    "tasks": {"model": Task, "form": TaskForm, "title": "Завдання", "singular": "завдання", "columns": [("Назва", "title"), ("Проєкт", "project"), ("Статус", "get_status_display"), ("Дедлайн", "due_date")]},
    "clients": {"model": Client, "form": ClientForm, "title": "Клієнти", "singular": "клієнта", "columns": [("Компанія", "company_name"), ("Контакт", "contact_name"), ("Email", "email"), ("Телефон", "phone")]},
}

def staff_only(view):
    return staff_member_required(view, login_url="/admin/login/")

@staff_only
def dashboard(request):
    stats = [
        ("Відділи", Department.objects.count(), "departments"),
        ("Працівники", Employee.objects.count(), "employees"),
        ("Проєкти", Project.objects.count(), "projects"),
        ("Завдання", Task.objects.count(), "tasks"),
        ("Клієнти", Client.objects.count(), "clients"),
    ]
    return render(request, "company/dashboard/index.html", {"stats": stats})

@staff_only
def records(request, section):
    config = REGISTRY.get(section)
    if not config:
        return redirect("dashboard")
    qs = config["model"].objects.all()
    term = request.GET.get("q", "").strip()
    if term:
        query = Q()
        for field in config["model"]._meta.fields:
            if getattr(field, "get_internal_type", lambda: "")() in ("CharField", "TextField", "EmailField"):
                query |= Q(**{f"{field.name}__icontains": term})
        qs = qs.filter(query)
    return render(request, "company/dashboard/records.html", {
        "section": section, "config": config, "records": qs, "term": term,
    })

@staff_only
def record_form(request, section, pk=None):
    config = REGISTRY.get(section)
    if not config:
        return redirect("dashboard")
    instance = get_object_or_404(config["model"], pk=pk) if pk else None
    form = config["form"](request.POST or None, instance=instance)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, f"Запис успішно {'оновлено' if instance else 'додано'}.")
        return redirect("dashboard-records", section=section)
    return render(request, "company/dashboard/form.html", {
        "section": section, "config": config, "form": form, "instance": instance,
    })

@staff_only
def record_delete(request, section, pk):
    config = REGISTRY.get(section)
    if not config:
        return redirect("dashboard")
    obj = get_object_or_404(config["model"], pk=pk)
    if request.method == "POST":
        obj.delete()
        messages.success(request, "Запис видалено.")
        return redirect("dashboard-records", section=section)
    return render(request, "company/dashboard/delete.html", {"object": obj, "config": config, "section": section})
