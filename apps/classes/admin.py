from django.contrib import admin
from .models import ClassPage, ClassActivity, WeeklyTopper, ClassNotice

@admin.register(ClassPage)
class ClassPageAdmin(admin.ModelAdmin):
    list_display = ['class_number', 'section', 'teacher']

@admin.register(ClassActivity)
class ClassActivityAdmin(admin.ModelAdmin):
    list_display  = ['title', 'class_page', 'created_at']
    list_filter   = ['class_page']

@admin.register(WeeklyTopper)
class WeeklyTopperAdmin(admin.ModelAdmin):
    list_display  = ['student_name', 'subject', 'score', 'rank', 'class_page', 'week']
    list_filter   = ['class_page', 'week']

@admin.register(ClassNotice)
class ClassNoticeAdmin(admin.ModelAdmin):
    list_display  = ['title', 'class_page', 'created_at']
    list_filter   = ['class_page']