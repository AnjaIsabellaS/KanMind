from rest_framework import generics
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from boards_app.api.permissions import IsBoardOwnerOrMember
from boards_app.models import Board
from tasks_app.models import Task
from .permissions import IsTaskBoardOwnerOrMember
from .serializers import TaskSerializer, TaskUpdateSerializer


class TaskCreateView(generics.CreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated & IsBoardOwnerOrMember]

    def create(self, request, *args, **kwargs):
        board = get_object_or_404(Board, pk=request.data.get('board'))
        self.check_object_permissions(request, board)
        return super().create(request, *args, **kwargs)


class AssignedToMeView(generics.ListAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(assignee=self.request.user)


class ReviewingView(generics.ListAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(reviewer=self.request.user)


class TaskDetailView(generics.UpdateAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskUpdateSerializer
    permission_classes = [IsAuthenticated & IsTaskBoardOwnerOrMember]
    http_method_names = ['patch']