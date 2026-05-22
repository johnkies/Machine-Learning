"""
Forms for the prediction app.
"""
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Student


class UserRegistrationForm(UserCreationForm):
    """Form for user registration."""
    first_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'First Name'
        })
    )
    last_name = forms.CharField(
        max_length=30,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Last Name'
        })
    )
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'Email Address'
        })
    )
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Username'
        })
    )
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Password'
        })
    )
    password2 = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm Password'
        })
    )
    
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'email', 'password1', 'password2')
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email is already registered.')
        return email


class StudentForm(forms.ModelForm):
    """Form for adding/editing student records."""
    
    class Meta:
        model = Student
        fields = ['student_name', 'email', 'attendance', 'quiz_score', 'assignment_score', 'midterm_exam', 'notes']
        widgets = {
            'student_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter student name',
                'required': True
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter student email',
                'type': 'email'
            }),
            'attendance': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Attendance percentage (0-100)',
                'min': '0',
                'max': '100',
                'step': '0.1',
                'required': True
            }),
            'quiz_score': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Average quiz score (0-100)',
                'min': '0',
                'max': '100',
                'step': '0.1',
                'required': True
            }),
            'assignment_score': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Average assignment score (0-100)',
                'min': '0',
                'max': '100',
                'step': '0.1',
                'required': True
            }),
            'midterm_exam': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Midterm exam score (0-100)',
                'min': '0',
                'max': '100',
                'step': '0.1',
                'required': True
            }),
            'notes': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Additional notes (optional)',
                'rows': 3
            }),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        attendance = cleaned_data.get('attendance')
        quiz_score = cleaned_data.get('quiz_score')
        assignment_score = cleaned_data.get('assignment_score')
        midterm_exam = cleaned_data.get('midterm_exam')
        
        # Validate scores are within range
        for field, value in [('attendance', attendance), ('quiz_score', quiz_score),
                             ('assignment_score', assignment_score), ('midterm_exam', midterm_exam)]:
            if value is not None and (value < 0 or value > 100):
                self.add_error(field, f'{field.replace("_", " ").title()} must be between 0 and 100.')
        
        return cleaned_data


class PredictionForm(forms.Form):
    """Form for making predictions without saving to database."""
    student_name = forms.CharField(
        max_length=255,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter student name',
            'required': True
        })
    )
    attendance = forms.FloatField(
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Attendance percentage (0-100)',
            'min': '0',
            'max': '100',
            'step': '0.1',
            'required': True
        })
    )
    quiz_score = forms.FloatField(
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Average quiz score (0-100)',
            'min': '0',
            'max': '100',
            'step': '0.1',
            'required': True
        })
    )
    assignment_score = forms.FloatField(
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Average assignment score (0-100)',
            'min': '0',
            'max': '100',
            'step': '0.1',
            'required': True
        })
    )
    midterm_exam = forms.FloatField(
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'Midterm exam score (0-100)',
            'min': '0',
            'max': '100',
            'step': '0.1',
            'required': True
        })
    )
    
    def clean(self):
        cleaned_data = super().clean()
        attendance = cleaned_data.get('attendance')
        quiz_score = cleaned_data.get('quiz_score')
        assignment_score = cleaned_data.get('assignment_score')
        midterm_exam = cleaned_data.get('midterm_exam')
        
        # Validate scores are within range
        for field, value in [('attendance', attendance), ('quiz_score', quiz_score),
                             ('assignment_score', assignment_score), ('midterm_exam', midterm_exam)]:
            if value is not None and (value < 0 or value > 100):
                self.add_error(field, f'{field.replace("_", " ").title()} must be between 0 and 100.')
        
        return cleaned_data
