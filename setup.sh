#!/bin/bash

# Setup script for Student Grade Prediction System (macOS/Linux)

echo ""
echo "========================================"
echo "Student Grade Prediction System Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed."
    echo "Please install Python 3.8+ from https://www.python.org/"
    exit 1
fi

echo "[1/5] Creating Virtual Environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists."
else
    python3 -m venv venv
    echo "Virtual environment created."
fi

echo ""
echo "[2/5] Activating Virtual Environment..."
source venv/bin/activate
echo "Virtual environment activated."

echo ""
echo "[3/5] Installing Dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "Error: Failed to install dependencies."
    exit 1
fi
echo "Dependencies installed successfully."

echo ""
echo "[4/5] Training ML Models..."
python ml_model/train_model.py
if [ $? -ne 0 ]; then
    echo "Error: Failed to train models."
    exit 1
fi
echo "Models trained successfully."

echo ""
echo "[5/5] Setting Up Database..."
python manage.py makemigrations
python manage.py migrate
if [ $? -ne 0 ]; then
    echo "Error: Failed to run migrations."
    exit 1
fi
echo "Database setup completed."

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Next Steps:"
echo "1. Create a superuser account:"
echo "   python manage.py createsuperuser"
echo ""
echo "2. Run the development server:"
echo "   python manage.py runserver"
echo ""
echo "3. Open your browser and visit:"
echo "   http://localhost:8000/"
echo ""
