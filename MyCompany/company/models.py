from django.db import models


class Department(models.Model):
    """Відділ компанії."""
    name = models.CharField("Назва", max_length=100)
    description = models.TextField("Опис", blank=True)
    location = models.CharField("Розташування", max_length=150, blank=True)
    created_at = models.DateTimeField("Дата створення", auto_now_add=True)

    def __str__(self):
        return self.name


class Employee(models.Model):
    """Працівник компанії."""
    first_name = models.CharField("Ім’я", max_length=100)
    last_name = models.CharField("Прізвище", max_length=100)
    email = models.EmailField("Електронна пошта", unique=True)
    position = models.CharField("Посада", max_length=100)
    department = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name="employees",
        verbose_name="Відділ"
    )

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Project(models.Model):
    """Проєкт компанії."""
    STATUS_CHOICES = [
        ("planned", "Запланований"),
        ("active", "Активний"),
        ("completed", "Завершений"),
    ]
    name = models.CharField("Назва", max_length=150)
    description = models.TextField("Опис", blank=True)
    start_date = models.DateField("Дата початку")
    end_date = models.DateField("Дата завершення", null=True, blank=True)
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default="planned")

    def __str__(self):
        return self.name


class Task(models.Model):
    """Завдання в межах проєкту."""
    STATUS_CHOICES = [
        ("new", "Нове"),
        ("in_progress", "У роботі"),
        ("done", "Виконано"),
    ]
    title = models.CharField("Назва", max_length=150)
    description = models.TextField("Опис", blank=True)
    due_date = models.DateField("Кінцевий термін", null=True, blank=True)
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default="new")
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="tasks", verbose_name="Проєкт")

    def __str__(self):
        return self.title


class Client(models.Model):
    """Клієнт компанії."""
    company_name = models.CharField("Назва компанії", max_length=150)
    contact_name = models.CharField("Контактна особа", max_length=150)
    email = models.EmailField("Електронна пошта")
    phone = models.CharField("Телефон", max_length=30)

    def __str__(self):
        return self.company_name
