# Student Grade Prediction System - API Documentation

Complete API reference for developers extending the system.

## Table of Contents

1. [Authentication Endpoints](#authentication-endpoints)
2. [Student Endpoints](#student-endpoints)
3. [Prediction Endpoints](#prediction-endpoints)
4. [Analytics Endpoints](#analytics-endpoints)
5. [Database Models](#database-models)
6. [Serialization](#serialization)
7. [Response Formats](#response-formats)
8. [Error Handling](#error-handling)

---

## Authentication Endpoints

### Register User

**Endpoint**: `POST /register/`

**Method**: POST

**Parameters**:
- `first_name` (string, required)
- `last_name` (string, required)
- `email` (string, required, unique)
- `username` (string, required, unique)
- `password1` (string, required)
- `password2` (string, required, must match password1)

**Example Request**:
```html
POST /register/
Content-Type: application/x-www-form-urlencoded

first_name=John&last_name=Doe&email=john@example.com&username=johndoe&password1=SecurePass123&password2=SecurePass123
```

**Success Response** (302 redirect):
- Redirects to dashboard after successful registration
- User account created in database

**Error Response** (400):
```json
{
  "errors": {
    "email": ["This email is already registered."],
    "username": ["A user with that username already exists."],
    "password2": ["The two password fields didn't match."]
  }
}
```

---

### Login User

**Endpoint**: `POST /login/`

**Method**: POST

**Parameters**:
- `username` (string, required)
- `password` (string, required)

**Example Request**:
```html
POST /login/
Content-Type: application/x-www-form-urlencoded

username=johndoe&password=SecurePass123
```

**Success Response** (302 redirect):
- Sets session cookie
- Redirects to dashboard

**Error Response** (401):
```
Invalid username or password.
```

---

### Logout User

**Endpoint**: `GET /logout/`

**Method**: GET

**Authentication**: Required (logged-in user)

**Response** (302 redirect):
- Clears session
- Redirects to home page

---

## Student Endpoints

### List Students

**Endpoint**: `GET /students/`

**Method**: GET

**Authentication**: Required

**Query Parameters**:
- `search` (string, optional) - Search by name, email, or ID
- `status` (string, optional) - Filter by status (Excellent, Good, Fair, Needs Improvement)
- `sort` (string, optional) - Sort field (default: -created_at)
- `page` (integer, optional) - Page number for pagination

**Example Request**:
```
GET /students/?search=John&status=Excellent&page=1
```

**Response**:
```html
<!-- Returns paginated HTML table with students -->
```

---

### Add Student

**Endpoint**: `POST /students/add/`

**Method**: POST

**Authentication**: Required

**Parameters**:
- `student_name` (string, required)
- `email` (string, optional)
- `attendance` (float, required, 0-100)
- `quiz_score` (float, required, 0-100)
- `assignment_score` (float, required, 0-100)
- `midterm_exam` (float, required, 0-100)
- `notes` (string, optional)

**Example Request**:
```json
POST /students/add/
Content-Type: application/x-www-form-urlencoded

student_name=Jane+Smith&email=jane@example.com&attendance=92&quiz_score=85&assignment_score=88&midterm_exam=90
```

**Success Response**:
```json
{
  "id": 1,
  "student_name": "Jane Smith",
  "email": "jane@example.com",
  "attendance": 92.0,
  "quiz_score": 85.0,
  "assignment_score": 88.0,
  "midterm_exam": 90.0,
  "predicted_final_grade": 88.5,
  "performance_status": "Good",
  "created_at": "2024-05-20T10:30:00Z"
}
```

**Error Response** (400):
```json
{
  "errors": {
    "attendance": ["Attendance must be between 0 and 100."]
  }
}
```

---

### Get Student Details

**Endpoint**: `GET /students/<id>/`

**Method**: GET

**Authentication**: Required

**URL Parameters**:
- `id` (integer, required) - Student ID

**Response**:
```html
<!-- Returns student detail page with information and prediction history -->
```

---

### Update Student

**Endpoint**: `POST /students/<id>/edit/`

**Method**: POST

**Authentication**: Required

**URL Parameters**:
- `id` (integer, required) - Student ID

**Parameters**:
- `student_name` (string, required)
- `email` (string, optional)
- `attendance` (float, required, 0-100)
- `quiz_score` (float, required, 0-100)
- `assignment_score` (float, required, 0-100)
- `midterm_exam` (float, required, 0-100)
- `notes` (string, optional)

**Success Response**:
- Redirects to student detail page
- Creates new prediction history entry

---

### Delete Student

**Endpoint**: `POST /students/<id>/delete/`

**Method**: POST

**Authentication**: Required

**URL Parameters**:
- `id` (integer, required) - Student ID

**Response**:
- Redirects to student list
- Removes student and related prediction history

---

## Prediction Endpoints

### Quick Prediction (No Save)

**Endpoint**: `GET,POST /predict/`

**Method**: GET or POST

**Authentication**: Required

**Parameters** (POST only):
- `student_name` (string, required)
- `attendance` (float, required, 0-100)
- `quiz_score` (float, required, 0-100)
- `assignment_score` (float, required, 0-100)
- `midterm_exam` (float, required, 0-100)

**Example Request**:
```json
POST /predict/
Content-Type: application/x-www-form-urlencoded

student_name=Test+Student&attendance=80&quiz_score=75&assignment_score=78&midterm_exam=82
```

**Response**:
```html
<!-- Returns prediction form with result -->
```

---

### API Prediction Endpoint

**Endpoint**: `POST /api/predict/`

**Method**: POST

**Authentication**: Required

**Content-Type**: application/json

**Request Body**:
```json
{
  "attendance": 80,
  "quiz_score": 75,
  "assignment_score": 78,
  "midterm_exam": 82
}
```

**Success Response** (200):
```json
{
  "success": true,
  "predicted_grade": 78.5,
  "performance_status": "Good",
  "color": "primary"
}
```

**Error Response** (400):
```json
{
  "error": "Invalid input data"
}
```

**Error Response** (500):
```json
{
  "error": "Model not available"
}
```

---

## Analytics Endpoints

### Dashboard Data (API)

**Endpoint**: `GET /api/dashboard-data/`

**Method**: GET

**Authentication**: Required

**Response**:
```json
{
  "performance": {
    "Excellent": 5,
    "Good": 8,
    "Fair": 3,
    "Needs Improvement": 2
  },
  "grades": [85.2, 92.1, 75.3, 88.9, 79.4],
  "averages": {
    "avg_attendance": 82.5,
    "avg_quiz": 78.3,
    "avg_assignment": 80.1,
    "avg_midterm": 77.9
  }
}
```

---

### Analytics Page

**Endpoint**: `GET /analytics/`

**Method**: GET

**Authentication**: Required

**Response**:
```html
<!-- Returns analytics page with charts and statistics -->
```

---

### Export Students

**Endpoint**: `GET /export/`

**Method**: GET

**Authentication**: Required

**Query Parameters**:
- `format` (string, optional) - Export format (default: csv)

**Response**:
- CSV file download with all student records

**CSV Format**:
```
ID,Name,Email,Attendance,Quiz Score,Assignment Score,Midterm Exam,Predicted Grade,Status,Created At
1,John Doe,john@example.com,92,85,88,90,88.25,Good,2024-05-20 10:30:00
```

---

## Database Models

### Student Model

```python
class Student(models.Model):
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    student_name = models.CharField(max_length=255)
    email = models.EmailField(blank=True, null=True)
    attendance = models.FloatField()  # 0-100
    quiz_score = models.FloatField()  # 0-100
    assignment_score = models.FloatField()  # 0-100
    midterm_exam = models.FloatField()  # 0-100
    predicted_final_grade = models.FloatField(null=True, blank=True)
    performance_status = models.CharField(
        max_length=20,
        choices=[
            ('Excellent', 'Excellent (90-100)'),
            ('Good', 'Good (80-89)'),
            ('Fair', 'Fair (70-79)'),
            ('Needs Improvement', 'Needs Improvement (<70)'),
        ]
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True, null=True)
```

### PredictionHistory Model

```python
class PredictionHistory(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    predicted_grade = models.FloatField()
    model_used = models.CharField(max_length=50)
    accuracy = models.FloatField(null=True, blank=True)
    predicted_at = models.DateTimeField(auto_now_add=True)
```

### ModelPerformance Model

```python
class ModelPerformance(models.Model):
    model_name = models.CharField(max_length=50, unique=True)
    accuracy = models.FloatField()
    mse = models.FloatField(null=True, blank=True)
    rmse = models.FloatField(null=True, blank=True)
    r2_score = models.FloatField(null=True, blank=True)
    training_samples = models.IntegerField(default=0)
    trained_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```

---

## Serialization

### Student Serialization (JSON)

```json
{
  "id": 1,
  "student_name": "John Doe",
  "email": "john@example.com",
  "attendance": 92.5,
  "quiz_score": 85.0,
  "assignment_score": 88.5,
  "midterm_exam": 90.0,
  "predicted_final_grade": 88.5,
  "performance_status": "Good",
  "created_at": "2024-05-20T10:30:00Z",
  "updated_at": "2024-05-20T10:30:00Z"
}
```

---

## Response Formats

### Success Response Format

```json
{
  "success": true,
  "message": "Operation completed successfully",
  "data": {
    // Resource data
  },
  "timestamp": "2024-05-20T10:30:00Z"
}
```

### Error Response Format

```json
{
  "success": false,
  "error": "Error message",
  "error_code": "INVALID_INPUT",
  "details": {
    "field": ["Error for field"]
  },
  "timestamp": "2024-05-20T10:30:00Z"
}
```

---

## Error Handling

### HTTP Status Codes

- **200 OK** - Request successful
- **201 Created** - Resource created
- **204 No Content** - Request successful, no content
- **400 Bad Request** - Invalid request data
- **401 Unauthorized** - Authentication required
- **403 Forbidden** - Insufficient permissions
- **404 Not Found** - Resource not found
- **500 Internal Server Error** - Server error

### Common Errors

```json
{
  "404": {
    "error": "Student not found",
    "message": "The requested student does not exist"
  },
  "401": {
    "error": "Authentication required",
    "message": "Please login to access this resource"
  },
  "400": {
    "error": "Validation error",
    "details": {
      "attendance": ["Must be between 0 and 100"]
    }
  }
}
```

---

## Pagination

### Query Parameters

- `page` - Page number (default: 1)
- `limit` - Items per page (default: 10)

### Response Format

```json
{
  "count": 50,
  "next": "http://api.example.com/students/?page=2",
  "previous": null,
  "results": [
    // Student objects
  ]
}
```

---

## Rate Limiting

Currently, no rate limiting is implemented. For production:

```python
# Install: pip install djangorestframework django-ratelimit

from rest_framework.throttles import UserRateThrottle

class UserRateThrottle(UserRateThrottle):
    scope = 'user'
    THROTTLE_RATES = {
        'user': '100/hour'
    }
```

---

## Authentication

### Session Authentication

Default authentication uses Django sessions. Login required for all endpoints except:

- `/`
- `/register/`
- `/login/`

### Token Authentication (Future)

To implement token authentication:

```python
# settings.py
INSTALLED_APPS = [
    'rest_framework.authtoken',
]

# views.py
from rest_framework.authtoken.models import Token
token = Token.objects.create(user=user)
```

---

## Development Tips

### Testing Endpoints

Use any HTTP client:

```bash
# Using curl
curl -X POST http://localhost:8000/api/predict/ \
  -H "Content-Type: application/json" \
  -d '{"attendance": 80, "quiz_score": 75, "assignment_score": 78, "midterm_exam": 82}'

# Using HTTPie
http POST http://localhost:8000/api/predict/ \
  attendance=80 quiz_score=75 assignment_score=78 midterm_exam=82

# Using Python requests
import requests
response = requests.post(
    'http://localhost:8000/api/predict/',
    json={
        'attendance': 80,
        'quiz_score': 75,
        'assignment_score': 78,
        'midterm_exam': 82
    }
)
```

### Debugging

Enable Django debug toolbar:

```python
# settings.py
DEBUG = True
INSTALLED_APPS = [
    'debug_toolbar',
]

# urls.py
from django.urls import include
urlpatterns = [
    path('__debug__/', include('debug_toolbar.urls')),
]
```

---

## Examples

### Complete Request/Response Example

**Request**:
```bash
POST /students/add/
Content-Type: application/x-www-form-urlencoded
Cookie: sessionid=abc123...

student_name=Jane+Smith&email=jane@example.com&attendance=90&quiz_score=85&assignment_score=88&midterm_exam=92&notes=Excellent+student
```

**Response** (302 Redirect):
```
Location: /students/42/
Set-Cookie: sessionid=abc123...
```

**Followed by:**
```html
GET /students/42/
<!-- Student detail page with prediction results -->
```

---

**API Documentation Complete!**

For questions or to contribute, visit our GitHub repository.
