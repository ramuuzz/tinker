from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Todo

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at', 'is_expired']
    list_filter = ['created_at']
    readonly_fields = ['created_at']