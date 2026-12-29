from django.urls import path
from .views import AssignedToMeView, ReviewingView, TaskCreateView, TaskDetailView

urlpatterns = [
    path('', TaskCreateView.as_view(), name='task-create'),
    path('<int:pk>/', TaskDetailView.as_view(), name='task-detail'),
    path('assigned-to-me/', AssignedToMeView.as_view(), name='assigned-to-me'),
    path('reviewing/', ReviewingView.as_view(), name='reviewing'),
]