"""
Django admin configuration for the prediction app.
"""
from django.contrib import admin
from .models import Student, PredictionHistory, ModelPerformance


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['id', 'student_name', 'email', 'user', 'predicted_final_grade', 'performance_status', 'created_at']
    list_filter = ['performance_status', 'created_at', 'user']
    search_fields = ['student_name', 'email', 'id']
    readonly_fields = ['created_at', 'updated_at', 'predicted_final_grade', 'performance_status']
    
    fieldsets = (
        ('Student Information', {
            'fields': ('user', 'student_name', 'email')
        }),
        ('Academic Scores', {
            'fields': ('attendance', 'quiz_score', 'assignment_score', 'midterm_exam')
        }),
        ('Prediction Results', {
            'fields': ('predicted_final_grade', 'performance_status', 'notes')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(PredictionHistory)
class PredictionHistoryAdmin(admin.ModelAdmin):
    list_display = ['student', 'predicted_grade', 'model_used', 'predicted_at']
    list_filter = ['model_used', 'predicted_at']
    search_fields = ['student__student_name']
    readonly_fields = ['predicted_at']


@admin.register(ModelPerformance)
class ModelPerformanceAdmin(admin.ModelAdmin):
    list_display = ['model_name', 'accuracy', 'r2_score', 'training_samples', 'trained_at']
    list_filter = ['trained_at']
    search_fields = ['model_name']
    readonly_fields = ['trained_at', 'updated_at']
