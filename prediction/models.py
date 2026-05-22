"""
Models for the prediction app.
"""
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Student(models.Model):
    """Model to store student academic records."""
    
    PERFORMANCE_CHOICES = [
        ('Excellent', 'Excellent (90-100)'),
        ('Good', 'Good (80-89)'),
        ('Fair', 'Fair (70-79)'),
        ('Needs Improvement', 'Needs Improvement (<70)'),
    ]
    
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='students')
    student_name = models.CharField(max_length=255)
    email = models.EmailField(unique=False, blank=True, null=True)
    attendance = models.FloatField(help_text="Attendance percentage (0-100)")
    quiz_score = models.FloatField(help_text="Average quiz score (0-100)")
    assignment_score = models.FloatField(help_text="Average assignment score (0-100)")
    midterm_exam = models.FloatField(help_text="Midterm exam score (0-100)")
    predicted_final_grade = models.FloatField(null=True, blank=True)
    performance_status = models.CharField(
        max_length=20,
        choices=PERFORMANCE_CHOICES,
        default='Fair',
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Students"
    
    def __str__(self):
        return f"{self.student_name} ({self.id})"
    
    def save(self, *args, **kwargs):
        """Override save to update performance status based on predicted grade."""
        if self.predicted_final_grade:
            if self.predicted_final_grade >= 90:
                self.performance_status = 'Excellent'
            elif self.predicted_final_grade >= 80:
                self.performance_status = 'Good'
            elif self.predicted_final_grade >= 70:
                self.performance_status = 'Fair'
            else:
                self.performance_status = 'Needs Improvement'
        super().save(*args, **kwargs)


class PredictionHistory(models.Model):
    """Model to store prediction history."""
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='predictions')
    predicted_grade = models.FloatField()
    model_used = models.CharField(max_length=50, default='Random Forest')
    accuracy = models.FloatField(null=True, blank=True)
    predicted_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-predicted_at']
        verbose_name_plural = "Prediction Histories"
    
    def __str__(self):
        return f"Prediction for {self.student.student_name} - {self.predicted_grade:.2f}"


class ModelPerformance(models.Model):
    """Model to track ML model performance metrics."""
    model_name = models.CharField(max_length=50, unique=True)
    accuracy = models.FloatField()
    mse = models.FloatField(null=True, blank=True)
    rmse = models.FloatField(null=True, blank=True)
    r2_score = models.FloatField(null=True, blank=True)
    training_samples = models.IntegerField(default=0)
    trained_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-accuracy']
    
    def __str__(self):
        return f"{self.model_name} - Accuracy: {self.accuracy:.2f}%"
