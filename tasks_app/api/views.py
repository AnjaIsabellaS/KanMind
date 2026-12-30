from rest_framework import generics
from rest_framework.generics import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from boards_app.api.permissions import IsBoardOwnerOrMember
from boards_app.models import Board
from tasks_app.models import Task
from .permissions import IsTaskBoardOwnerOrMember, IsTaskCreatorOrBoardOwner
from .serializers import CommentSerializer, TaskSerializer, TaskUpdateSerializer


class TaskCreateView(generics.CreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated & IsBoardOwnerOrMember]

    def create(self, request, *args, **kwargs):
        board = get_object_or_404(Board, pk=request.data.get('board'))
        self.check_object_permissions(request, board)
        return super().create(request, *args, **kwargs)

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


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


class TaskDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Task.objects.all()
    serializer_class = TaskUpdateSerializer
    permission_classes = [IsAuthenticated & IsTaskBoardOwnerOrMember]
    http_method_names = ['patch', 'delete']

    def get_permissions(self):
        if self.request.method == 'DELETE':
            return [IsAuthenticated(), IsTaskCreatorOrBoardOwner()]
        return super().get_permissions()


class CommentListView(generics.ListAPIView):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated & IsTaskBoardOwnerOrMember]

    def get_queryset(self):
        task = get_object_or_404(Task, pk=self.kwargs['task_id'])
        self.check_object_permissions(self.request, task)
        return task.comments.order_by('created_at')