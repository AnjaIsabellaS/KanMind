from django.db import models
from boards_app.models import Board


class Task(models.Model):
    board = models.ForeignKey(Board, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=150)
    status = models.CharField(max_length=20, default='to-do')
    priority = models.CharField(max_length=20, default='medium')

    def __str__(self):
        return self.title
