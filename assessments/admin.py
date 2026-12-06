from django.contrib import admin
from .models import Assessment, Alert, FollowUp

@admin.register(Assessment)
class AssessmentAdmin(admin.ModelAdmin):
    list_display = ('id', 'student', 'risk_level', 'risk_probability', 'assessor', 'created_at')
    list_filter = ('risk_level', 'created_at')
    search_fields = ('student__student_code',)
    readonly_fields = ('risk_probability', 'risk_level', 'created_at')

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ('id', 'assessment', 'status', 'updated_at')
    list_filter = ('status',)

@admin.register(FollowUp)
class FollowUpAdmin(admin.ModelAdmin):
    list_display = ('id', 'alert', 'user', 'created_at')
    readonly_fields = ('created_at',)
