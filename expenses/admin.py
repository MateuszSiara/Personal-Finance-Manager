from django.contrib import admin
from .models import Expense


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('title', 'amount', 'category', 'date')

    list_filter = ('category', 'date')

    search_fields = ('title', 'description')

    date_hierarchy = 'date'

    list_per_page = 20

    fieldsets = (
        ('Podstawowe informacje', {
            'fields': ('title', 'amount', 'date')
        }),
        ('Szczegóły', {
            'fields': ('category', 'description'),
            'classes': ('collapse',),
        }),
    )