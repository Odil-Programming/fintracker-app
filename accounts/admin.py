from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительно', {
            'fields': ('default_currency', 'monthly_budget')
        }),
    )
    list_display = ['username', 'email', 'default_currency', 'monthly_budget', 'is_active']
    list_filter = ['is_active', 'is_staff', 'default_currency']
