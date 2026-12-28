from django.urls import path
from .views import AssignedToMeView, ReviewingView

urlpatterns = [
    path('assigned-to-me/', AssignedToMeView.as_view(), name='assigned-to-me'),
    path('reviewing/', ReviewingView.as_view(), name='reviewing'),
]