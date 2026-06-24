from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Task
from .serializer import TaskSerializer
from .permission import IsOwner

# Create your views here

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated,IsOwner]
    
    def get_queryset(self):
        return Task.objects.filter(
            user=self.request.user
        )
    

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

       
    @action(detail=True, methods=['post'])
    def mark_completed(self, request, pk=None):
        task = self.get_object()
        task.status = 'Completed'
        task.save()
        return Response({'status': 'Task marked as completed'})



