from django.contrib import admin

from .models import Category, Recurrence, Transaction


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "type", "color", "user")
    list_filter = ("type",)
    search_fields = ("name",)


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("description", "amount", "date", "category", "user")
    list_filter = ("category__type", "category")
    search_fields = ("description",)
    date_hierarchy = "date"


@admin.register(Recurrence)
class RecurrenceAdmin(admin.ModelAdmin):
    list_display = ("description", "amount", "day_of_month", "category", "user", "active")
    list_filter = ("category__type", "active")
    search_fields = ("description",)
