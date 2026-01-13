from django.contrib import admin
from .models import Budget

@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ['category', 'amount', 'spent', 'remaining', 'progress', 'period']
    list_filter = ['period', 'category__type']
    
    def progress(self, obj):
        return f"{obj.progress:.1f}%"
    progress.admin_order_field = 'spent'
