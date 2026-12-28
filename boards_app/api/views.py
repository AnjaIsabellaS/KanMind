from django.db.models import Q
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from boards_app.models import Board
from .permissions import IsBoardOwnerOrMember
from .serializers import BoardDetailSerializer, BoardSerializer, BoardUpdateSerializer


class BoardListCreateView(generics.ListCreateAPIView):
    serializer_class = BoardSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Board.objects.filter(Q(owner=user) | Q(members=user)).distinct()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class BoardDetailView(generics.RetrieveUpdateAPIView):
    queryset = Board.objects.all()
    permission_classes = [IsAuthenticated & IsBoardOwnerOrMember]
    http_method_names = ['get', 'patch']

    def get_serializer_class(self):
        if self.request.method == 'PATCH':
            return BoardUpdateSerializer
        return BoardDetailSerializer