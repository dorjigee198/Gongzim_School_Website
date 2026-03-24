from django.contrib import admin
from .models import Club, ClubActivity

@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display        = ['name', 'teacher', 'members', 'is_active']
    prepopulated_fields = {'slug': ('name',)}

@admin.register(ClubActivity)
class ClubActivityAdmin(admin.ModelAdmin):
    list_display = ['title', 'club', 'created_at']
    list_filter  = ['club']