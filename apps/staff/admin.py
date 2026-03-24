from django.contrib import admin
from .models import StaffProfile, Department

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(StaffProfile)
class StaffProfileAdmin(admin.ModelAdmin):
    list_display  = ['full_name', 'role', 'department', 'email', 'is_active']
    list_filter   = ['role', 'department', 'is_active']
    search_fields = ['full_name', 'email']