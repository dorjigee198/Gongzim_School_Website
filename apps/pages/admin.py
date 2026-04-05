from django.contrib import admin
from .models import ContactMessage, SiteSettings

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at', 'is_read']
    list_filter = ['is_read', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = [
        ('About — Vision & Mission', {'fields': ['vision', 'mission', 'motto']}),
        ('About — History',          {'fields': ['history']}),
        ('About — Core Values',      {'fields': ['core_values']}),
        ('About — Stats',            {'fields': ['student_count']}),
        ('Contact Info',             {'fields': ['address', 'phone', 'email', 'office_hours']}),
        ('Social Links',             {'fields': ['facebook_url', 'youtube_url']}),
    ]

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
