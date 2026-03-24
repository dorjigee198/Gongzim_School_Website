from django.contrib import admin
from .models import SchoolActivity

@admin.register(SchoolActivity)
class SchoolActivityAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'date']
    list_filter  = ['category']