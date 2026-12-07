""""Admin settings for the garden planner app's models."""
from django.contrib import admin
from .models import Vegetable, Reminder


@admin.register(Vegetable)
class VegetableAdmin(admin.ModelAdmin):
    """Admin options for Vegetables."""
    list_display = ("name", "season")
    list_filter = ("season",)
    search_fields = ("name",)


admin.site.register(Reminder)

