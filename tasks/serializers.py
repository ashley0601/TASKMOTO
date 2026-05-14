from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    status = serializers.SerializerMethodField()
    overdue = serializers.SerializerMethodField()

    class Meta:
        model = Task
        fields = [
            'id',
            'title',
            'description',
            'category',
            'priority',
            'due_date',
            'is_completed',
            'status',
            'overdue',
            'created_at',
            'updated_at',
        ]

    def get_status(self, obj):
        return obj.status_label()

    def get_overdue(self, obj):
        return obj.is_overdue()