from django.urls import path
from .views import AssignedToMeView

urlpatterns = [
    path('assigned-to-me/', AssignedToMeView.as_view(), name='assigned-to-me'),
]