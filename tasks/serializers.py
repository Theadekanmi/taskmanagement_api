from rest_framework import serializers
from django.contrib.auth.models import User
from django.utils import timezone
from .models import Task, TaskHistory

class UserSerializer(serializers.ModelSerializer):
    task_count = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'task_count']
    
    def get_task_count(self, obj):
        return obj.tasks.count()

class TaskSerializer(serializers.ModelSerializer):
    user_username = serializers.CharField(source='user.username', read_only=True)
    is_overdue = serializers.SerializerMethodField()
    
    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'due_date', 'priority', 'status', 
                 'user', 'user_username', 'created_at', 'updated_at', 'completed_at', 'is_overdue']
        read_only_fields = ['user', 'created_at', 'updated_at', 'completed_at']
    
    def get_is_overdue(self, obj):
        if obj.status == 'COMPLETED':
            return False
        return obj.due_date < timezone.now()
    
    def validate_due_date(self, value):
        if value <= timezone.now():
            raise serializers.ValidationError("Due date must be in the future.")
        return value

class TaskStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ['id', 'status', 'completed_at']
        read_only_fields = ['id', 'completed_at']

class TaskHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskHistory
        fields = ['id', 'task', 'action', 'timestamp', 'notes']
        read_only_fields = ['timestamp']
