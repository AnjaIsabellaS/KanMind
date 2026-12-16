from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    first_name = None
    last_name = None
    fullname = models.CharField(max_length=150)
    email = models.EmailField(unique=True)

    def get_full_name(self):
        return self.fullname
