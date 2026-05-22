"""
URL configuration for the prediction app.
"""
from django.urls import path
from . import views

urlpatterns = [
    # Authentication
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    
    # Dashboard
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Student Management
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.add_student, name='add_student'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/<int:pk>/edit/', views.edit_student, name='edit_student'),
    path('students/<int:pk>/delete/', views.delete_student, name='delete_student'),
    
    # Predictions
    path('predict/', views.predict_grade, name='predict'),
    
    # Analytics
    path('analytics/', views.analytics, name='analytics'),
    path('export/', views.export_students, name='export_students'),
    
    # API endpoints
    path('api/predict/', views.api_predict, name='api_predict'),
    path('api/dashboard-data/', views.api_dashboard_data, name='api_dashboard_data'),
]
