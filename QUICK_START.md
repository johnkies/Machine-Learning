# Quick Start Guide

Get your Student Grade Prediction System up and running in 5 minutes!

## Windows Users

1. **Extract/Open the project folder**
   - Navigate to the project directory in File Explorer

2. **Run Setup**
   - Double-click `setup.bat`
   - Wait for all steps to complete
   - Follow the on-screen instructions

3. **Create Admin Account**
   ```
   python manage.py createsuperuser
   ```
   - Enter username, email, and password as prompted

4. **Start the Server**
   - Double-click `run.bat`
   - OR run: `python manage.py runserver`

5. **Access the Application**
   - Open your browser
   - Go to: `http://localhost:8000/`

## macOS/Linux Users

1. **Open Terminal**
   - Navigate to the project directory
   ```bash
   cd path/to/student-grade-prediction
   ```

2. **Make Setup Script Executable**
   ```bash
   chmod +x setup.sh
   chmod +x run.sh
   ```

3. **Run Setup**
   ```bash
   ./setup.sh
   ```
   - Wait for all steps to complete
   - Follow the on-screen instructions

4. **Create Admin Account**
   ```
   python manage.py createsuperuser
   ```
   - Enter username, email, and password as prompted

5. **Start the Server**
   ```bash
   ./run.sh
   ```
   - OR run: `python manage.py runserver`

6. **Access the Application**
   - Open your browser
   - Go to: `http://localhost:8000/`

## Manual Setup (Any OS)

If you prefer to set up manually:

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Train ML models
python ml_model/train_model.py

# 5. Run migrations
python manage.py makemigrations
python manage.py migrate

# 6. Create superuser
python manage.py createsuperuser

# 7. Run server
python manage.py runserver
```

## First Steps After Launch

1. **Register a New Account** (or use default credentials if set)
   - Click "Register" on the home page
   - Fill in your information
   - Click "Create Account"

2. **Add a Student**
   - Go to "Students" → "Add New Student"
   - Enter student information:
     - Name: John Doe
     - Attendance: 85
     - Quiz Score: 78
     - Assignment Score: 82
     - Midterm Exam: 75
   - Click "Add Student & Predict"

3. **View Dashboard**
   - Go to "Dashboard"
   - See instant grade prediction
   - View performance metrics

4. **Make Another Prediction**
   - Go to "Predict"
   - Enter scores for a new student (not saved)
   - Get instant predictions

## Features Overview

✅ **Authentication**: Secure login/registration system
✅ **Student Management**: Add, edit, delete student records
✅ **AI Predictions**: Instant grade predictions using ML
✅ **Dashboard**: Interactive analytics and insights
✅ **Analytics**: Performance charts and statistics
✅ **Export**: Download data as CSV
✅ **Search**: Find students quickly
✅ **Mobile Friendly**: Works on all devices

## Troubleshooting

**Problem**: "Command not found" or "Python is not recognized"
- **Solution**: Make sure Python is installed and added to PATH
- Download from: https://www.python.org/

**Problem**: "Module not found" errors
- **Solution**: Make sure virtual environment is activated
- Run: `pip install -r requirements.txt`

**Problem**: Database errors
- **Solution**: Run migrations again:
```bash
python manage.py migrate
```

**Problem**: Port 8000 is already in use
- **Solution**: Use a different port:
```bash
python manage.py runserver 8001
```

**Problem**: Models not loading
- **Solution**: Re-train the models:
```bash
python ml_model/train_model.py
```

## Default Test Account

After setup, you can test with these credentials:

**Website**: http://localhost:8000/
**Username**: admin (if you set it up)
**Password**: (the one you created)

Or create a new account by registering.

## Getting Help

- Check the full README.md for detailed documentation
- Visit: https://docs.djangoproject.com/
- For ML questions: https://scikit-learn.org/

## Next Steps

After you're comfortable with the basics:

1. Explore the Admin Panel: `/admin/`
2. Add more students
3. Generate reports
4. Customize the colors/styling
5. Deploy to production

---

**Happy Grade Predicting! 🎓**
