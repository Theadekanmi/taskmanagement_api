from rest_framework import generics, status, filters
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User
from django.utils import timezone
from django_filters.rest_framework import DjangoFilterBackend
import django_filters

from .models import Task, TaskHistory
from .serializers import UserSerializer, TaskSerializer, TaskStatusSerializer, TaskHistorySerializer
from .permissions import IsTaskOwner

class TaskFilter(django_filters.FilterSet):
    status = django_filters.ChoiceFilter(choices=Task.STATUS_CHOICES)
    priority = django_filters.ChoiceFilter(choices=Task.PRIORITY_CHOICES)
    due_date_from = django_filters.DateTimeFilter(field_name='due_date', lookup_expr='gte')
    due_date_to = django_filters.DateTimeFilter(field_name='due_date', lookup_expr='lte')
    
    class Meta:
        model = Task
        fields = ['status', 'priority', 'due_date_from', 'due_date_to']

class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = TaskFilter
    ordering_fields = ['due_date', 'priority', 'created_at']
    ordering = ['-created_at']
    
    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        task = serializer.save(user=self.request.user)
        TaskHistory.objects.create(task=task, action='created', notes=f'Task "{task.title}" created')

class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsTaskOwner]
    
    def get_queryset(self):
        return Task.objects.filter(user=self.request.user)

@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def toggle_task_status(request, pk):
    try:
        task = Task.objects.get(pk=pk, user=request.user)
        
        if task.status == 'PENDING':
            task.mark_completed()
            message = 'Task marked as completed'
        else:
            task.mark_pending()
            message = 'Task marked as pending'
        
        serializer = TaskStatusSerializer(task)
        return Response({'message': message, 'task': serializer.data})
        
    except Task.DoesNotExist:
        return Response({'error': 'Task not found'}, status=status.HTTP_404_NOT_FOUND)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def task_statistics(request):
    user_tasks = Task.objects.filter(user=request.user)
    
    stats = {
        'total_tasks': user_tasks.count(),
        'completed_tasks': user_tasks.filter(status='COMPLETED').count(),
        'pending_tasks': user_tasks.filter(status='PENDING').count(),
        'overdue_tasks': user_tasks.filter(due_date__lt=timezone.now(), status='PENDING').count(),
    }
    
    return Response(stats)

@api_view(['GET'])
def api_overview(request):
    api_urls = {
        'Authentication': {
            'Register': '/auth/register/',
            'Login': '/auth/login/',
            'Refresh Token': '/auth/refresh/',
            'User Profile': '/api/user/profile/',
        },
        'Tasks': {
            'List/Create Tasks': '/api/tasks/',
            'Task Detail': '/api/tasks/<int:id>/',
            'Toggle Status': '/api/tasks/<int:id>/toggle/',
            'Task Statistics': '/api/tasks/stats/',
        },
        'Filters': {
            'Filter by Status': '/api/tasks/?status=COMPLETED',
            'Filter by Priority': '/api/tasks/?priority=HIGH',
            'Sort by Due Date': '/api/tasks/?ordering=due_date',
        }
    }
    return Response(api_urls)
