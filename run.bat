@echo off
REM Run Development Server (Windows)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo.
echo Starting Django development server...
echo.
echo Server running at: http://localhost:8000/
echo Press Ctrl+C to stop the server.
echo.

python manage.py runserver

pause
