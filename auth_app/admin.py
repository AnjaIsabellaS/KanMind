from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'fullname', 'is_staff']
    search_fields = ['username', 'email', 'fullname']
    fieldsets = [
        ('User', {'fields': ['username', 'password', 'fullname', 'email',
                             'is_active', 'is_staff', 'is_superuser']}),
    ]
    add_fieldsets = [
        ('New user', {'fields': ['username', 'fullname', 'email',
                                 'password1', 'password2']}),
    ]


admin.site.register(User, CustomUserAdmin)
