from django import forms
from .models import Department, Employee, Project, Task, Client

class CyberModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs["class"] = "field-control"
            if isinstance(field.widget, forms.Textarea):
                field.widget.attrs["rows"] = 3

class DepartmentForm(CyberModelForm):
    class Meta:
        model = Department
        fields = "__all__"

class EmployeeForm(CyberModelForm):
    class Meta:
        model = Employee
        fields = "__all__"

class ProjectForm(CyberModelForm):
    class Meta:
        model = Project
        fields = "__all__"

class TaskForm(CyberModelForm):
    class Meta:
        model = Task
        fields = "__all__"

class ClientForm(CyberModelForm):
    class Meta:
        model = Client
        fields = "__all__"
