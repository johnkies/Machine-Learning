"""
Views for the prediction app.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse, HttpResponse
from django.views.decorators.http import require_POST
from django.db.models import Q, Avg, Count
from django.utils import timezone
from django.core.paginator import Paginator
import json
from datetime import timedelta

from .models import Student, PredictionHistory, ModelPerformance, User
from .forms import UserRegistrationForm, StudentForm, PredictionForm
from .ml_utils import ModelPredictor, get_performance_status, get_performance_color


# ============ Authentication Views ============

def home(request):
    """Home page view."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    context = {
        'total_students': Student.objects.count(),
        'total_users': User.objects.count(),
    }
    return render(request, 'home.html', context)


def register(request):
    """User registration view."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created successfully! Welcome {username}.')
            login(request, user)
            return redirect('dashboard')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'register.html', {'form': form})


def login_view(request):
    """User login view."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    
    return render(request, 'login.html')


@login_required(login_url='login')
def logout_view(request):
    """User logout view."""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


# ============ Dashboard Views ============

@login_required(login_url='login')
def dashboard(request):
    """Dashboard view with analytics."""
    user = request.user
    
    # Get user's students
    students = Student.objects.filter(user=user)
    
    # Calculate statistics
    total_students = students.count()
    average_predicted_grade = students.aggregate(Avg('predicted_final_grade'))['predicted_final_grade__avg']
    
    # Get recent predictions
    recent_predictions = PredictionHistory.objects.filter(
        student__user=user
    ).select_related('student').order_by('-predicted_at')[:10]
    
    # Get model performance
    best_model = ModelPerformance.objects.order_by('-accuracy').first()
    
    # Performance status distribution
    performance_counts = {
        'Excellent': students.filter(performance_status='Excellent').count(),
        'Good': students.filter(performance_status='Good').count(),
        'Fair': students.filter(performance_status='Fair').count(),
        'Needs Improvement': students.filter(performance_status='Needs Improvement').count(),
    }
    
    # Recent students
    recent_students = students.order_by('-created_at')[:5]
    
    context = {
        'total_students': total_students,
        'average_predicted_grade': average_predicted_grade,
        'recent_predictions': recent_predictions,
        'best_model': best_model,
        'performance_counts': performance_counts,
        'recent_students': recent_students,
    }
    
    return render(request, 'dashboard.html', context)


# ============ Student Management Views ============

@login_required(login_url='login')
def student_list(request):
    """View to display list of all students."""
    user = request.user
    students = Student.objects.filter(user=user)
    
    # Search functionality
    search_query = request.GET.get('search', '')
    if search_query:
        students = students.filter(
            Q(student_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(id__icontains=search_query)
        )
    
    # Filter by performance status
    status_filter = request.GET.get('status', '')
    if status_filter:
        students = students.filter(performance_status=status_filter)
    
    # Sorting
    sort_by = request.GET.get('sort', '-created_at')
    students = students.order_by(sort_by)
    
    # Pagination
    paginator = Paginator(students, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'students': page_obj,
        'search_query': search_query,
        'status_filter': status_filter,
        'sort_by': sort_by,
    }
    
    return render(request, 'student_list.html', context)


@login_required(login_url='login')
def add_student(request):
    """Add a new student record."""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.user = request.user
            
            # Make prediction
            predictor = ModelPredictor()
            if predictor.is_available:
                predicted_grade = predictor.predict(
                    student.attendance,
                    student.quiz_score,
                    student.assignment_score,
                    student.midterm_exam
                )
                student.predicted_final_grade = predicted_grade
                student.performance_status = get_performance_status(predicted_grade)
            
            student.save()
            
            # Record prediction history
            if student.predicted_final_grade:
                PredictionHistory.objects.create(
                    student=student,
                    predicted_grade=student.predicted_final_grade,
                    model_used='Random Forest'
                )
            
            messages.success(request, f'Student {student.student_name} added successfully!')
            return redirect('student_detail', pk=student.id)
    else:
        form = StudentForm()
    
    return render(request, 'add_student.html', {'form': form})


@login_required(login_url='login')
def student_detail(request, pk):
    """View student details."""
    student = get_object_or_404(Student, id=pk, user=request.user)
    prediction_history = PredictionHistory.objects.filter(student=student).order_by('-predicted_at')
    
    context = {
        'student': student,
        'prediction_history': prediction_history,
        'performance_color': get_performance_color(student.performance_status),
    }
    
    return render(request, 'student_detail.html', context)


@login_required(login_url='login')
def edit_student(request, pk):
    """Edit a student record."""
    student = get_object_or_404(Student, id=pk, user=request.user)
    
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student = form.save(commit=False)
            
            # Re-make prediction
            predictor = ModelPredictor()
            if predictor.is_available:
                predicted_grade = predictor.predict(
                    student.attendance,
                    student.quiz_score,
                    student.assignment_score,
                    student.midterm_exam
                )
                student.predicted_final_grade = predicted_grade
                student.performance_status = get_performance_status(predicted_grade)
            
            student.save()
            
            # Record new prediction
            if student.predicted_final_grade:
                PredictionHistory.objects.create(
                    student=student,
                    predicted_grade=student.predicted_final_grade,
                    model_used='Random Forest'
                )
            
            messages.success(request, f'Student {student.student_name} updated successfully!')
            return redirect('student_detail', pk=student.id)
    else:
        form = StudentForm(instance=student)
    
    return render(request, 'edit_student.html', {'form': form, 'student': student})


@login_required(login_url='login')
def delete_student(request, pk):
    """Delete a student record."""
    student = get_object_or_404(Student, id=pk, user=request.user)
    student_name = student.student_name
    
    if request.method == 'POST':
        student.delete()
        messages.success(request, f'Student {student_name} deleted successfully!')
        return redirect('student_list')
    
    return render(request, 'delete_student.html', {'student': student})


# ============ Prediction Views ============

@login_required(login_url='login')
def predict_grade(request):
    """Make a one-time prediction without saving."""
    prediction_result = None
    
    if request.method == 'POST':
        form = PredictionForm(request.POST)
        if form.is_valid():
            predictor = ModelPredictor()
            
            if not predictor.is_available:
                messages.error(request, 'ML Model is not available. Please contact administrator.')
            else:
                attendance = form.cleaned_data['attendance']
                quiz_score = form.cleaned_data['quiz_score']
                assignment_score = form.cleaned_data['assignment_score']
                midterm_exam = form.cleaned_data['midterm_exam']
                student_name = form.cleaned_data['student_name']
                
                predicted_grade = predictor.predict(
                    attendance, quiz_score, assignment_score, midterm_exam
                )
                
                performance_status = get_performance_status(predicted_grade)
                
                prediction_result = {
                    'student_name': student_name,
                    'predicted_grade': round(predicted_grade, 2),
                    'performance_status': performance_status,
                    'color': get_performance_color(performance_status),
                    'attendance': attendance,
                    'quiz_score': quiz_score,
                    'assignment_score': assignment_score,
                    'midterm_exam': midterm_exam,
                }
    else:
        form = PredictionForm()
    
    context = {
        'form': form,
        'prediction_result': prediction_result,
    }
    
    return render(request, 'predict.html', context)


# ============ API Views (for AJAX) ============

@login_required(login_url='login')
@require_POST
def api_predict(request):
    """API endpoint for making predictions (AJAX)."""
    try:
        data = json.loads(request.body)
        
        predictor = ModelPredictor()
        if not predictor.is_available:
            return JsonResponse({'error': 'Model not available'}, status=500)
        
        predicted_grade = predictor.predict(
            data.get('attendance'),
            data.get('quiz_score'),
            data.get('assignment_score'),
            data.get('midterm_exam')
        )
        
        performance_status = get_performance_status(predicted_grade)
        
        return JsonResponse({
            'success': True,
            'predicted_grade': round(predicted_grade, 2),
            'performance_status': performance_status,
            'color': get_performance_color(performance_status),
        })
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)


@login_required(login_url='login')
def api_dashboard_data(request):
    """API endpoint for dashboard data (for charts)."""
    user = request.user
    students = Student.objects.filter(user=user)
    
    # Performance distribution
    performance_counts = {
        'Excellent': students.filter(performance_status='Excellent').count(),
        'Good': students.filter(performance_status='Good').count(),
        'Fair': students.filter(performance_status='Fair').count(),
        'Needs Improvement': students.filter(performance_status='Needs Improvement').count(),
    }
    
    # Grade distribution
    grades = list(students.values_list('predicted_final_grade', flat=True).exclude(predicted_final_grade__isnull=True))
    
    # Average scores
    avg_data = students.aggregate(
        avg_attendance=Avg('attendance'),
        avg_quiz=Avg('quiz_score'),
        avg_assignment=Avg('assignment_score'),
        avg_midterm=Avg('midterm_exam'),
    )
    
    return JsonResponse({
        'performance': performance_counts,
        'grades': grades,
        'averages': avg_data,
    })


# ============ Admin/Analytics Views ============

@login_required(login_url='login')
def analytics(request):
    """Analytics and insights view."""
    user = request.user
    students = Student.objects.filter(user=user)
    
    # Time-based analytics
    last_7_days = timezone.now() - timedelta(days=7)
    last_30_days = timezone.now() - timedelta(days=30)
    
    stats = {
        'total_students': students.count(),
        'students_last_7_days': students.filter(created_at__gte=last_7_days).count(),
        'students_last_30_days': students.filter(created_at__gte=last_30_days).count(),
        'avg_predicted_grade': students.aggregate(Avg('predicted_final_grade'))['predicted_final_grade__avg'],
        'avg_attendance': students.aggregate(Avg('attendance'))['attendance__avg'],
        'avg_quiz': students.aggregate(Avg('quiz_score'))['quiz_score__avg'],
        'avg_assignment': students.aggregate(Avg('assignment_score'))['assignment_score__avg'],
        'avg_midterm': students.aggregate(Avg('midterm_exam'))['midterm_exam__avg'],
    }
    
    # Performance distribution
    performance_dist = {}
    for status in ['Excellent', 'Good', 'Fair', 'Needs Improvement']:
        count = students.filter(performance_status=status).count()
        percentage = (count / stats['total_students'] * 100) if stats['total_students'] > 0 else 0
        performance_dist[status] = {'count': count, 'percentage': round(percentage, 2)}
    
    context = {
        'stats': stats,
        'performance_dist': performance_dist,
    }
    
    return render(request, 'analytics.html', context)


@login_required(login_url='login')
def export_students(request):
    """Export student records to CSV."""
    import csv
    
    user = request.user
    students = Student.objects.filter(user=user)
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="students_export.csv"'
    
    writer = csv.writer(response)
    writer.writerow(['ID', 'Name', 'Email', 'Attendance', 'Quiz Score', 'Assignment Score', 
                     'Midterm Exam', 'Predicted Grade', 'Status', 'Created At'])
    
    for student in students:
        writer.writerow([
            student.id,
            student.student_name,
            student.email or '',
            student.attendance,
            student.quiz_score,
            student.assignment_score,
            student.midterm_exam,
            student.predicted_final_grade or '',
            student.performance_status,
            student.created_at.strftime('%Y-%m-%d %H:%M:%S'),
        ])
    
    return response
