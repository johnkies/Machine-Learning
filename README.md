# Student Grade Prediction System

A comprehensive Django-based Machine Learning application for predicting student final grades based on academic performance data.

## Features

### Core Features
- **User Authentication**: Secure login and registration system
- **Student Management**: Add, edit, view, and delete student records
- **Grade Prediction**: AI-powered predictions using multiple ML models
- **Dashboard**: Interactive dashboard with real-time analytics
- **Prediction History**: Track all predictions made in the system
- **Search & Filter**: Find students by name, email, or ID
- **Responsive Design**: Modern, mobile-friendly user interface

### Machine Learning
- **Multiple Models**: Linear Regression, Random Forest, Decision Tree
- **Model Comparison**: Automatic selection of the best performing model
- **Data Scaling**: StandardScaler for feature normalization
- **Performance Metrics**: R², MSE, RMSE, MAE calculation
- **Model Persistence**: Save and load trained models with Joblib

### Analytics & Reporting
- **Performance Charts**: Visualize student performance distribution
- **Average Scores**: Track average attendance and test scores
- **Export Data**: Download student records as CSV
- **Insights**: View trends and patterns in student performance

## Project Structure

```
student-grade-prediction/
├── grade_prediction/          # Django project settings
│   ├── settings.py           # Project settings
│   ├── urls.py               # URL routing
│   ├── wsgi.py               # WSGI config
│   └── asgi.py               # ASGI config
├── prediction/               # Django app
│   ├── models.py             # Database models
│   ├── views.py              # View functions
│   ├── forms.py              # Form classes
│   ├── urls.py               # App URLs
│   ├── admin.py              # Admin configuration
│   ├── ml_utils.py           # ML utilities
│   └── templatetags/         # Custom template tags
├── ml_model/                 # Machine learning
│   ├── train_model.py        # Training script
│   ├── trained_model.joblib  # Trained model (generated)
│   └── scaler.joblib         # Feature scaler (generated)
├── templates/                # HTML templates
│   ├── base.html             # Base template
│   ├── home.html             # Home page
│   ├── login.html            # Login page
│   ├── register.html         # Registration page
│   ├── dashboard.html        # Dashboard
│   ├── student_list.html     # Student list
│   ├── add_student.html      # Add student form
│   ├── edit_student.html     # Edit student form
│   ├── delete_student.html   # Delete confirmation
│   ├── student_detail.html   # Student detail view
│   ├── predict.html          # Prediction form
│   └── analytics.html        # Analytics page
├── static/                   # Static files (CSS, JS, images)
├── media/                    # User uploaded files
├── db.sqlite3               # SQLite database (created after migrations)
├── manage.py                # Django management script
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone or Download the Project

```bash
cd path/to/student-grade-prediction
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Settings (Optional)

Edit `grade_prediction/settings.py` to configure:
- Database (SQLite, MySQL, PostgreSQL)
- Email settings for notifications
- Security settings

### Step 5: Train ML Model

```bash
python ml_model/train_model.py
```

This will:
- Generate synthetic student data (200 records)
- Train three models (Linear Regression, Random Forest, Decision Tree)
- Compare model performance
- Save the best model and scaler to `ml_model/` folder

**Output:**
```
============================================================
GRADE PREDICTION MODEL TRAINING
============================================================

Loaded dataset with 200 student records
Features: attendance, quiz_score, assignment_score, midterm_exam
Target: final_grade

============================================================
TRAINING MACHINE LEARNING MODELS
============================================================

1. Training Linear Regression...
   Linear Regression - Train R²: 0.9823, Test R²: 0.9756
   RMSE: 1.2345, MAE: 0.9876

2. Training Random Forest Regressor...
   Random Forest - Train R²: 0.9950, Test R²: 0.9892
   RMSE: 0.8901, MAE: 0.6789

3. Training Decision Tree Regressor...
   Decision Tree - Train R²: 0.9889, Test R²: 0.9750
   RMSE: 1.3456, MAE: 1.0234

============================================================
Selected Best Model: RANDOM_FOREST
============================================================

Saving models...
✓ Saved: ml_model/linear_regression.joblib
✓ Saved: ml_model/random_forest.joblib
✓ Saved: ml_model/decision_tree.joblib
✓ Saved: ml_model/trained_model.joblib
✓ Saved: ml_model/scaler.joblib
```

### Step 6: Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### Step 8: Run Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Usage

### 1. Access the Application
- Open `http://localhost:8000/` in your browser
- You'll see the home page with system information

### 2. Create Account
- Click "Get Started" or "Register"
- Fill in your details (First Name, Last Name, Email, Username, Password)
- Click "Create Account"

### 3. Login
- Enter your username and password
- Click "Sign In"

### 4. Add Students
- Go to "Students" → "Add New Student"
- Enter student information:
  - Student Name
  - Email (optional)
  - Attendance Percentage (0-100)
  - Quiz Average Score (0-100)
  - Assignment Average Score (0-100)
  - Midterm Exam Score (0-100)
- Click "Add Student & Predict"

### 5. View Predictions
- The system automatically predicts the final grade
- View results on the student detail page
- Performance status: Excellent (90-100), Good (80-89), Fair (70-79), Needs Improvement (<70)

### 6. Dashboard
- View overall statistics
- See recent predictions
- Monitor performance distribution
- Access quick actions

### 7. Analytics
- View average scores across all students
- See performance distribution charts
- Export student data as CSV

### 8. Make Quick Prediction
- Go to "Predict" tab
- Enter scores for any student (data not saved)
- Get instant prediction

## Model Performance

The system uses three ML models:

### Linear Regression
- **Pros**: Simple, fast, interpretable
- **Cons**: Assumes linear relationship
- **Use**: Baseline predictions

### Random Forest Regressor
- **Pros**: High accuracy, handles non-linearity
- **Cons**: Slower than linear regression
- **Use**: Default/best model (usually)
- **Features**: 100 trees, max depth 10

### Decision Tree Regressor
- **Pros**: Interpretable, handles non-linear relationships
- **Cons**: May overfit
- **Use**: Comparison/backup model
- **Features**: Max depth 10

**Automatic Model Selection**: The system automatically selects the best performing model based on test R² score during training.

## Database Models

### Student
- `id` (Primary Key)
- `user` (Foreign Key to User)
- `student_name` (CharField)
- `email` (EmailField)
- `attendance` (FloatField)
- `quiz_score` (FloatField)
- `assignment_score` (FloatField)
- `midterm_exam` (FloatField)
- `predicted_final_grade` (FloatField)
- `performance_status` (CharField: Excellent, Good, Fair, Needs Improvement)
- `created_at` (DateTimeField)
- `updated_at` (DateTimeField)
- `notes` (TextField)

### PredictionHistory
- Records all predictions made
- Tracks model used and timestamp
- Links to Student record

### ModelPerformance
- Stores ML model metrics
- Tracks training samples
- Records accuracy, R², MSE, RMSE

## API Endpoints

### Authentication
- `POST /register/` - User registration
- `POST /login/` - User login
- `GET /logout/` - User logout

### Student Management
- `GET /students/` - List all students
- `POST /students/add/` - Add new student
- `GET /students/<id>/` - View student details
- `POST /students/<id>/edit/` - Edit student
- `POST /students/<id>/delete/` - Delete student

### Predictions
- `GET /predict/` - Prediction form
- `POST /predict/` - Make prediction
- `POST /api/predict/` - API prediction endpoint

### Analytics
- `GET /dashboard/` - Dashboard
- `GET /analytics/` - Analytics page
- `GET /api/dashboard-data/` - Dashboard data (JSON)
- `GET /export/` - Export students as CSV

## Configuration

### Django Settings (grade_prediction/settings.py)

```python
# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # Change for MySQL/PostgreSQL
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Email Configuration (for optional features)
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'

# Security
DEBUG = True  # Set to False in production
SECRET_KEY = 'change-this-in-production'
ALLOWED_HOSTS = ['*']
```

### Environment Variables (Optional)

Create a `.env` file in the project root:

```
DEBUG=True
SECRET_KEY=your-secret-key-here
DATABASE_URL=sqlite:///db.sqlite3
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

## Deployment

### Production Checklist

```bash
# 1. Set DEBUG to False
DEBUG = False

# 2. Update ALLOWED_HOSTS
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']

# 3. Collect static files
python manage.py collectstatic --noinput

# 4. Create production database
python manage.py migrate --database=default

# 5. Use production server (Gunicorn, Waitress, etc.)
```

### Using Gunicorn

```bash
# Install Gunicorn
pip install gunicorn

# Run server
gunicorn grade_prediction.wsgi:application --bind 0.0.0.0:8000
```

### Docker Deployment

Create `Dockerfile`:

```dockerfile
FROM python:3.9

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
RUN python manage.py migrate
RUN python manage.py collectstatic --noinput

CMD ["gunicorn", "grade_prediction.wsgi:application", "--bind", "0.0.0.0:8000"]
```

## Troubleshooting

### Issue: "Model not found"
**Solution**: Run `python ml_model/train_model.py` to train and save models

### Issue: "ModuleNotFoundError" when importing ML model
**Solution**: Ensure all packages in `requirements.txt` are installed

### Issue: Database errors
**Solution**: 
```bash
python manage.py makemigrations
python manage.py migrate
```

### Issue: Static files not loading
**Solution**: 
```bash
python manage.py collectstatic
```

### Issue: Port 8000 already in use
**Solution**: 
```bash
python manage.py runserver 8001
```

## Advanced Features

### Optional Enhancements

1. **Email Notifications**
   - Send alerts for low predicted grades
   - Configure in settings and views

2. **Dark Mode**
   - Add dark theme toggle in base.html
   - Implement with CSS variables

3. **PDF Export**
   - Add ReportLab for PDF generation
   - Create detailed reports

4. **Teacher Admin Panel**
   - Enhanced permissions
   - Bulk operations
   - Advanced analytics

5. **Data Visualization**
   - More Chart.js charts
   - Real-time updates
   - Comparative analysis

## Performance Optimization

1. **Database Indexing**
   - Add indexes on frequently queried fields
   - Use `db_index=True` in model fields

2. **Caching**
   - Cache prediction results
   - Use Django cache framework

3. **Query Optimization**
   - Use `select_related()` and `prefetch_related()`
   - Avoid N+1 queries

4. **Model Optimization**
   - Reduce feature set if needed
   - Use simpler models for faster predictions
   - Implement batch predictions

## Security Recommendations

1. **Change SECRET_KEY** before deployment
2. **Enable CSRF protection** (enabled by default)
3. **Use HTTPS** in production
4. **Hash passwords** (Django handles this)
5. **Sanitize user inputs** (Django forms do this)
6. **Set DEBUG = False** in production
7. **Use environment variables** for sensitive data
8. **Implement rate limiting** for API endpoints
9. **Regular backups** of database
10. **Keep dependencies updated**

## Support & Documentation

- Django Documentation: https://docs.djangoproject.com/
- Scikit-learn Documentation: https://scikit-learn.org/
- Bootstrap 5 Documentation: https://getbootstrap.com/docs/5.0/
- Chart.js Documentation: https://www.chartjs.org/

## License

MIT License - Feel free to use this project for personal or commercial purposes.

## Contributors

Created as a comprehensive Machine Learning + Django project for student grade prediction.

## Changelog

### Version 1.0.0
- Initial release
- Core features implemented
- ML models integrated
- Dashboard and analytics
- Responsive UI

---

**Happy Predicting! 🎓**
