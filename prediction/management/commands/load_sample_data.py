"""
Django management command to load sample student data for testing.
Usage: python manage.py load_sample_data
"""
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from prediction.models import Student
from prediction.ml_utils import ModelPredictor, get_performance_status
import random


class Command(BaseCommand):
    help = 'Load sample student data for testing purposes'

    def add_arguments(self, parser):
        parser.add_argument(
            '--users',
            type=int,
            default=1,
            help='Number of users to create'
        )
        parser.add_argument(
            '--students',
            type=int,
            default=10,
            help='Number of students to create per user'
        )

    def handle(self, *args, **options):
        num_users = options['users']
        num_students_per_user = options['students']
        
        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS('Loading Sample Data'))
        self.stdout.write(self.style.SUCCESS('='*60 + '\n'))
        
        # Create sample users
        users = []
        for i in range(num_users):
            username = f'teacher{i+1}'
            if User.objects.filter(username=username).exists():
                user = User.objects.get(username=username)
                self.stdout.write(self.style.WARNING(f'User {username} already exists'))
            else:
                user = User.objects.create_user(
                    username=username,
                    email=f'teacher{i+1}@example.com',
                    password='testpass123',
                    first_name=f'Teacher',
                    last_name=f'{i+1}'
                )
                users.append(user)
                self.stdout.write(self.style.SUCCESS(f'✓ Created user: {username}'))
        
        if not users:
            users = list(User.objects.all()[:num_users])
        
        # Generate student names
        first_names = ['John', 'Sarah', 'Mike', 'Emily', 'David', 'Lisa', 'James', 'Karen', 'Robert', 'Mary']
        last_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez']
        
        # Load ML predictor
        predictor = ModelPredictor()
        
        if not predictor.is_available:
            self.stdout.write(self.style.ERROR('✗ ML model is not available. Please run: python ml_model/train_model.py'))
            return
        
        # Create sample students
        students_created = 0
        for user in users:
            for i in range(num_students_per_user):
                first_name = random.choice(first_names)
                last_name = random.choice(last_names)
                student_name = f'{first_name} {last_name}'
                
                # Generate realistic scores
                attendance = random.uniform(60, 100)
                quiz_score = random.uniform(50, 100)
                assignment_score = random.uniform(55, 100)
                midterm_exam = random.uniform(40, 100)
                
                # Make prediction
                predicted_grade = predictor.predict(
                    attendance, quiz_score, assignment_score, midterm_exam
                )
                performance_status = get_performance_status(predicted_grade)
                
                # Create student
                student = Student.objects.create(
                    user=user,
                    student_name=student_name,
                    email=f'{student_name.lower().replace(" ", ".")}@example.com',
                    attendance=attendance,
                    quiz_score=quiz_score,
                    assignment_score=assignment_score,
                    midterm_exam=midterm_exam,
                    predicted_final_grade=predicted_grade,
                    performance_status=performance_status,
                    notes=f'Sample student #{i+1}'
                )
                
                students_created += 1
                self.stdout.write(
                    self.style.SUCCESS(
                        f'✓ Created: {student_name} (Grade: {predicted_grade:.1f}, Status: {performance_status})'
                    )
                )
        
        self.stdout.write(self.style.SUCCESS('\n' + '='*60))
        self.stdout.write(self.style.SUCCESS(f'✓ Successfully created {students_created} sample students'))
        self.stdout.write(self.style.SUCCESS('='*60 + '\n'))
