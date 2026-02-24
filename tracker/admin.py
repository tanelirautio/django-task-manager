from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("title", "status", "priority", "due_date", "created_at")
    list_filter = ("status", "priority", "due_date")
    search_fields = ("title", "description")
    ordering = ("-created_at",)
    date_hierarchy = "due_date"

    fieldsets = (
        (None, {"fields": ("title", "description")}),
        ("Planning", {"fields": ("status", "priority", "due_date")}),
        ("Timestamps", {"fields": ("created_at", "updated_at"), "classes": ("collapse",)}),
    )
    readonly_fields = ("created_at", "updated_at")
