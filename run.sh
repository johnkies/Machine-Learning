#!/bin/bash

# Run Development Server (macOS/Linux)

echo "Activating virtual environment..."
source venv/bin/activate

echo ""
echo "Starting Django development server..."
echo ""
echo "Server running at: http://localhost:8000/"
echo "Press Ctrl+C to stop the server."
echo ""

python manage.py runserver
