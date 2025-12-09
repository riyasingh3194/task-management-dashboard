from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from apps.core import views

router = routers.DefaultRouter()
router.register(r'tasks', views.TaskViewSet, basename='task')
router.register(r'projects', views.ProjectViewSet, basename='project')
router.register(r'teams', views.TeamViewSet, basename='team')
router.register(r'comments', views.CommentViewSet, basename='comment')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api/auth/', include('rest_framework.urls')),
]
