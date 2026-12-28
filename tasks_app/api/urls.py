from django.urls import path
from .views import AssignedToMeView, ReviewingView, TaskCreateView

urlpatterns = [
    path('', TaskCreateView.as_view(), name='task-create'),
    path('assigned-to-me/', AssignedToMeView.as_view(), name='assigned-to-me'),
    path('reviewing/', ReviewingView.as_view(), name='reviewing'),
]