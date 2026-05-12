# dashboard/admin.py
from django.contrib import admin
from .models import Profile, Category, Transaction, Budget

# Setting Header Admin
admin.site.site_header = "SmartFinance Administration"
admin.site.site_title = "SmartFinance Admin Portal"
admin.site.index_title = "Welcome to SmartFinance Management"

# Daftarkan Model kamu di sini agar muncul di dashboard admin
@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ('date', 'user', 'type', 'category', 'amount')
    list_filter = ('type', 'date', 'category')
    search_fields = ('description', 'user__username')

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon')

@admin.register(Budget)
class BudgetAdmin(admin.ModelAdmin):
    list_display = ('user', 'category', 'amount_limit', 'month')

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'total_balance', 'preferred_currency')