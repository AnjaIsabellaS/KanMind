from django.urls import path
from .views import AssignedToMeView, CommentListView, ReviewingView, TaskCreateView, TaskDetailView

urlpatterns = [
    path('', TaskCreateView.as_view(), name='task-create'),
    path('<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
    path('<int:task_id>/comments/', CommentListView.as_view(), name='comment-list'),
    path('assigned-to-me/', AssignedToMeView.as_view(), name='assigned-to-me'),
    path('reviewing/', ReviewingView.as_view(), name='reviewing'),
]