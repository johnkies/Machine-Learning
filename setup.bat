@echo off
REM Setup script for Student Grade Prediction System (Windows)

echo.
echo ========================================
echo Student Grade Prediction System Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH.
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Creating Virtual Environment...
if exist venv (
    echo Virtual environment already exists.
) else (
    python -m venv venv
    echo Virtual environment created.
)

echo.
echo [2/5] Activating Virtual Environment...
call venv\Scripts\activate.bat
echo Virtual environment activated.

echo.
echo [3/5] Installing Dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo Error: Failed to install dependencies.
    pause
    exit /b 1
)
echo Dependencies installed successfully.

echo.
echo [4/5] Training ML Models...
python ml_model\train_model.py
if errorlevel 1 (
    echo Error: Failed to train models.
    pause
    exit /b 1
)
echo Models trained successfully.

echo.
echo [5/5] Setting Up Database...
python manage.py makemigrations
python manage.py migrate
if errorlevel 1 (
    echo Error: Failed to run migrations.
    pause
    exit /b 1
)
echo Database setup completed.

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next Steps:
echo 1. Create a superuser account:
echo    python manage.py createsuperuser
echo.
echo 2. Run the development server:
echo    python manage.py runserver
echo.
echo 3. Open your browser and visit:
echo    http://localhost:8000/
echo.
pause
