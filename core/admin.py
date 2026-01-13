from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Transaction

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'type', 'color_preview', 'user']
    list_filter = ['type', 'user']
    search_fields = ['name']
    
    def color_preview(self, obj):
        return format_html(
            '<span style="background-color: {}; width: 20px; height: 20px; display: inline-block; border-radius: 3px;"></span> {}',
            obj.color, obj.color
        )
    color_preview.short_description = 'Цвет'

@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    date_hierarchy = 'date'
    list_display = ['date', 'type', 'amount_currency', 'category', 'user']
    list_filter = ['type', 'category', 'currency', 'date', 'user']
    search_fields = ['description', 'amount']
    
    fieldsets = (
        ('Основное', {
            'fields': ('date', 'type', 'amount', 'currency')
        }),
        ('Категория', {
            'fields': ('category',)
        }),
        ('Детали', {
            'fields': ('description', 'user'),
            'classes': ('collapse',)
        }),
    )

    def amount_currency(self, obj):
        return f"{obj.amount} {obj.currency}"
    amount_currency.short_description = 'Сумма'
    amount_currency.admin_order_field = 'amount'
