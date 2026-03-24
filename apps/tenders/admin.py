from django.contrib import admin
from .models import Tender, Download

@admin.register(Tender)
class TenderAdmin(admin.ModelAdmin):
    list_display = ['title', 'ref_number', 'category', 'status', 'deadline']
    list_filter  = ['status', 'category']

@admin.register(Download)
class DownloadAdmin(admin.ModelAdmin):
    list_display = ['title', 'size', 'created_at']