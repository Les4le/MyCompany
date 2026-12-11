from rest_framework.routers import DefaultRouter
from .api import DepartmentViewSet, EmployeeViewSet, ProjectViewSet, TaskViewSet, ClientViewSet

router = DefaultRouter()
router.register('departments', DepartmentViewSet)
router.register('employees', EmployeeViewSet)
router.register('projects', ProjectViewSet)
router.register('tasks', TaskViewSet)
router.register('clients', ClientViewSet)

urlpatterns = router.urls
