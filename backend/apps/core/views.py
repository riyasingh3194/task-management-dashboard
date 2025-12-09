from rest_framework import viewsets, permissions
from .models import Team, Project, Task, Comment, TimeLog, Notification
from .serializers import TeamSerializer, ProjectSerializer, TaskSerializer, CommentSerializer, TimeLogSerializer, NotificationSerializer
from rest_framework.decorators import action
from rest_framework.response import Response

class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all().select_related('project')
    serializer_class = TaskSerializer

    @action(detail=False, methods=['get'])
    def overdue(self, request):
        from django.utils import timezone
        today = timezone.now().date()
        qs = self.queryset.filter(due_date__lt=today, status__in=['todo','in_progress'])
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

class TimeLogViewSet(viewsets.ModelViewSet):
    queryset = TimeLog.objects.all()
    serializer_class = TimeLogSerializer

class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
