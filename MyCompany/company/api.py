from rest_framework import viewsets
from rest_framework.permissions import AllowAny
from .models import Department, Employee, Project, Task, Client
from .serializers import (
    DepartmentSerializer, EmployeeSerializer, ProjectSerializer,
    TaskSerializer, ClientSerializer,
)


class OpenLocalApiViewSet(viewsets.ModelViewSet):
    permission_classes = [AllowAny]


class DepartmentViewSet(OpenLocalApiViewSet):
    queryset = Department.objects.all().order_by('id')
    serializer_class = DepartmentSerializer


class EmployeeViewSet(OpenLocalApiViewSet):
    queryset = Employee.objects.select_related('department').all().order_by('id')
    serializer_class = EmployeeSerializer


class ProjectViewSet(OpenLocalApiViewSet):
    queryset = Project.objects.all().order_by('id')
    serializer_class = ProjectSerializer


class TaskViewSet(OpenLocalApiViewSet):
    queryset = Task.objects.select_related('project').all().order_by('id')
    serializer_class = TaskSerializer


class ClientViewSet(OpenLocalApiViewSet):
    queryset = Client.objects.all().order_by('id')
    serializer_class = ClientSerializer
