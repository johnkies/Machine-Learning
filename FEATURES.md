# Features Guide

Comprehensive guide to all features in the Student Grade Prediction System.

## Table of Contents

1. [Authentication Features](#authentication-features)
2. [Dashboard Features](#dashboard-features)
3. [Student Management](#student-management)
4. [Prediction Features](#prediction-features)
5. [Analytics Features](#analytics-features)
6. [Export Features](#export-features)
7. [Admin Features](#admin-features)

---

## Authentication Features

### User Registration

**Location**: Home Page → "Register" Button

**Features**:
- ✅ First Name field
- ✅ Last Name field
- ✅ Email field (must be unique)
- ✅ Username field (must be unique)
- ✅ Password field (secure)
- ✅ Password confirmation
- ✅ Real-time validation
- ✅ Error messages

**How to Use**:
1. Click "Register" on home page or navbar
2. Fill in all required fields
3. Click "Create Account"
4. You'll be logged in automatically
5. Redirected to dashboard

**Validation**:
- Email must be unique
- Password minimum 8 characters
- Passwords must match
- Username must be unique

### User Login

**Location**: Home Page → "Login" Button

**Features**:
- ✅ Username/Email login
- ✅ Password field
- ✅ Remember me option (future)
- ✅ Session management
- ✅ Error handling

**How to Use**:
1. Click "Login" on home page
2. Enter username and password
3. Click "Sign In"
4. Session created
5. Redirected to dashboard

### User Logout

**Location**: Navbar → Profile Dropdown → "Logout"

**Features**:
- ✅ Session termination
- ✅ Automatic redirect
- ✅ Secure logout
- ✅ Confirmation message

---

## Dashboard Features

### Dashboard Overview

**Location**: After Login

**Components**:
1. **Statistics Cards** (Top)
   - Total Students count
   - Average predicted grade
   - Model accuracy
   - Recent predictions count

2. **Performance Distribution Chart**
   - Doughnut chart showing status distribution
   - Excellent, Good, Fair, Needs Improvement
   - Interactive legend

3. **Performance Summary** (Right side)
   - Breakdown by status
   - Count for each category
   - Color-coded badges

4. **Recent Predictions Table**
   - Last 5 predictions
   - Student name
   - Grade
   - Model used
   - Date/Time

5. **Recent Students Table**
   - Last 5 added students
   - Performance status
   - Predicted grades
   - Date added

6. **Quick Actions Bar**
   - Add Student button
   - Make Prediction button
   - View Students button
   - View Analytics button
   - Export Data button

### Real-Time Updates

- Dashboard data updates when new students are added
- Charts refresh after predictions
- Statistics automatically calculate

---

## Student Management

### List Students

**Location**: Navbar → "Students" or Dashboard Quick Actions

**Features**:

1. **Search Functionality**
   - Search by student name
   - Search by email
   - Search by student ID
   - Real-time search results

2. **Filtering**
   - Filter by performance status
   - Options: All, Excellent, Good, Fair, Needs Improvement
   - Combined search + filter

3. **Sorting**
   - By name (A-Z, Z-A)
   - By grade (ascending/descending)
   - By date (newest/oldest)
   - By attendance (highest/lowest)

4. **Pagination**
   - 10 students per page
   - Navigation buttons
   - Page indicator

5. **Table Columns**
   - Student ID
   - Name
   - Email
   - Attendance %
   - Quiz Score
   - Assignment Score
   - Midterm Score
   - Predicted Grade
   - Performance Status
   - Actions

6. **Row Actions**
   - View icon (detail page)
   - Edit icon (edit form)
   - Delete icon (delete confirmation)

### Add Student

**Location**: Students → "Add New Student" or Dashboard

**Features**:

1. **Student Information Section**
   - Student name (required)
   - Email (optional)

2. **Academic Scores Section**
   - Attendance % (0-100)
   - Quiz score (0-100)
   - Assignment score (0-100)
   - Midterm exam (0-100)

3. **Additional Information**
   - Notes (optional, multiline)

4. **Validation**
   - All scores between 0-100
   - Student name required
   - Real-time validation
   - Error messages

5. **Automatic Prediction**
   - Predicts final grade after adding
   - Shows performance status
   - Creates prediction history

6. **Success Feedback**
   - Confirmation message
   - Redirects to student detail page
   - Shows prediction results

### View Student Details

**Location**: Students → Click Student Name or View Icon

**Displays**:

1. **Prediction Result Card**
   - Predicted final grade (large)
   - Performance icon
   - Performance badge
   - Status color-coded

2. **Academic Performance Card**
   - Attendance percentage
   - Quiz score
   - Assignment score
   - Midterm exam score
   - Color-coded display

3. **Additional Information Card**
   - Email address
   - Created date/time
   - Last updated date/time
   - Student notes

4. **Summary Sidebar**
   - Average score calculation
   - Performance category
   - Detailed status explanation
   - Actionable recommendations

5. **Prediction History Section**
   - Last 5 predictions
   - Grade
   - Model used
   - Prediction timestamp

6. **Action Buttons**
   - Edit button (modify scores)
   - Delete button (remove student)
   - Back button (to list)

### Edit Student

**Location**: Students → Click Student → "Edit Button"

**Features**:

1. **Editable Fields**
   - Student name
   - Email
   - All academic scores
   - Notes

2. **Automatic Re-prediction**
   - System recalculates grade
   - Updates performance status
   - Creates new history entry
   - Preserves old history

3. **Validation**
   - Same as add student
   - Scores must be 0-100
   - Real-time validation

4. **Current Info Sidebar**
   - Shows current prediction
   - Current performance status
   - Quick reference

5. **Success Feedback**
   - Confirmation message
   - Shows new prediction
   - Redirects to detail page

### Delete Student

**Location**: Students → Click Student → "Delete Button"

**Features**:

1. **Confirmation Page**
   - Student name displayed
   - Student ID shown
   - Email shown
   - Predicted grade shown

2. **Warning Message**
   - "This action cannot be undone"
   - Clear danger indicator
   - Prevents accidental deletion

3. **Confirmation Button**
   - "Yes, Delete Permanently" button
   - Cancel button to go back

4. **Post-Deletion**
   - Success message
   - Redirects to student list
   - Student and history removed
   - Related predictions deleted

---

## Prediction Features

### Quick Prediction (No Save)

**Location**: Navbar → "Predict" or Dashboard

**Features**:

1. **Input Form** (Left side)
   - Student name (for reference only)
   - Attendance percentage
   - Quiz score
   - Assignment score
   - Midterm exam

2. **Real-Time Progress Bars**
   - Visual representation of scores
   - Updates as you type
   - Color-coded by subject
   - Percentage display

3. **Immediate Results** (Right side)
   - Shows prediction result
   - Large grade display
   - Performance status
   - Icons and colors
   - Actionable recommendations

4. **No Data Storage**
   - Predictions not saved
   - Temporary calculations only
   - Perfect for "what-if" scenarios
   - Multiple predictions possible

5. **Form Validation**
   - All scores 0-100
   - Real-time feedback
   - Error highlighting
   - Helper text

### Automatic Predictions

**When Triggered**:
- When adding a new student
- When editing student scores
- Through API endpoint
- Via batch import (future)

**What Happens**:
- ML model loads trained weights
- Features normalized with scaler
- Prediction made in < 100ms
- Performance status calculated
- History entry created
- Database updated

---

## Analytics Features

### Dashboard Analytics

**Location**: Dashboard Page (visible to logged-in users)

**Components**:

1. **Statistics Cards**
   - Total students
   - Average grade
   - Model accuracy
   - Recent predictions

2. **Performance Distribution Chart**
   - Doughnut/pie chart
   - By status category
   - Interactive legend
   - Hover information

3. **Performance Breakdown**
   - Student counts per status
   - Percentages
   - Color indicators
   - Actionable insights

4. **Recent Data**
   - Recent predictions list
   - Recent students list
   - Quick access buttons

### Analytics Page

**Location**: Navbar → "Analytics"

**Features**:

1. **Time-Based Statistics**
   - Total students
   - Last 7 days additions
   - Last 30 days additions
   - Growth tracking

2. **Performance Metrics**
   - Average attendance
   - Average quiz score
   - Average assignment score
   - Average midterm exam
   - Average predicted grade

3. **Distribution Analysis**
   - Excellent (90-100): count & %
   - Good (80-89): count & %
   - Fair (70-79): count & %
   - Needs Improvement (<70): count & %

4. **Performance Charts**
   - Bar chart: Average scores
   - Doughnut chart: Distribution
   - Interactive legends
   - Zoom capabilities

5. **Export Functionality**
   - Download as CSV
   - All student records
   - All scores
   - All predictions

### Chart Types Supported

1. **Doughnut Charts**
   - Status distribution
   - Department breakdown
   - Category visualization

2. **Bar Charts**
   - Score comparisons
   - Time series data
   - Performance metrics

3. **Line Charts** (Configurable)
   - Trends over time
   - Performance growth
   - Grade progression

---

## Export Features

### CSV Export

**Location**: Analytics → "Export as CSV" or Dashboard

**Exported Data**:
- Student ID
- Name
- Email
- Attendance
- Quiz score
- Assignment score
- Midterm exam
- Predicted grade
- Performance status
- Created at timestamp

**File Format**:
```csv
ID,Name,Email,Attendance,Quiz Score,Assignment Score,Midterm Exam,Predicted Grade,Status,Created At
1,Jane Smith,jane@example.com,92,85,88,90,88.25,Good,2024-05-20 10:30:00
```

**Download Options**:
- Direct file download
- Automatic browser save
- Custom filename
- Timestamp added to filename

**Use Cases**:
- Excel analysis
- Data backup
- Report generation
- External system integration
- Print reports

---

## Admin Features

### Django Admin Panel

**Location**: `/admin/`

**Access**: Superuser only

**Models Available**:

1. **Students**
   - List all students per user
   - Filter by status, date
   - Search by name/email
   - Bulk actions
   - Edit directly in admin

2. **Prediction History**
   - View all predictions
   - Filter by model used
   - Search by student
   - Track prediction timeline

3. **Model Performance**
   - View model metrics
   - Accuracy comparison
   - Training sample counts
   - Auto-ordered by accuracy

### User Management

**Features**:
- Add new users
- Edit user information
- Set permissions
- Activate/deactivate accounts
- View user related data

---

## Advanced Features

### Performance Status Categories

**Excellent (90-100)**
- ✅ Outstanding student
- ✅ Consistent high performance
- ✅ Recommendation: Maintain excellence
- 🔴 Badge color: Green

**Good (80-89)**
- ✅ Above average performance
- ✅ Solid grades
- ✅ Recommendation: Continue improvement
- 🔵 Badge color: Blue

**Fair (70-79)**
- ⚠️ Average performance
- ⚠️ Room for improvement
- ⚠️ Recommendation: Focus on weak areas
- 🟠 Badge color: Orange

**Needs Improvement (<70)**
- ❌ Below average
- ❌ Immediate action needed
- ❌ Recommendation: Extra help/tutoring
- 🔴 Badge color: Red

### Model Information

**Linear Regression**
- Accuracy: ~97%
- Speed: Fast
- Interpretability: High
- Use: Baseline model

**Random Forest** (Default)
- Accuracy: ~99%
- Speed: Medium
- Interpretability: Medium
- Use: Primary model
- Features: 100 trees, max depth 10

**Decision Tree**
- Accuracy: ~97%
- Speed: Medium
- Interpretability: High
- Use: Comparison model
- Features: Max depth 10

---

## Tips & Tricks

### Maximize Efficiency

1. **Bulk Operations** (Future)
   - Import multiple students at once
   - Batch predictions
   - Bulk exports

2. **Keyboard Shortcuts** (Future)
   - Quick navigation
   - Form submission
   - Search activation

3. **Custom Views** (Future)
   - Save custom filters
   - Bookmarked reports
   - Custom dashboards

### Best Practices

1. **Data Quality**
   - Ensure accurate score input
   - Regular data backups
   - Monthly data reviews

2. **Performance**
   - Archive old students
   - Regular database maintenance
   - Clear prediction history periodically

3. **Security**
   - Change password regularly
   - Logout after use
   - Don't share login credentials

---

**Feature Documentation Complete!**

For more information, see:
- [README.md](README.md) - Full documentation
- [API_DOCUMENTATION.md](API_DOCUMENTATION.md) - API reference
- [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) - Project architecture
