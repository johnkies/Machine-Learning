"""
Utilities for loading and using trained models in Django views.
"""
try:
    import joblib
    import numpy as np
except Exception:
    joblib = None
    np = None
from pathlib import Path
from django.conf import settings


class ModelPredictor:
    """Wrapper class for making predictions using the trained model."""
    
    _instance = None
    _model = None
    _scaler = None
    _best_model_name = None
    
    def __new__(cls):
        """Implement singleton pattern to load model only once."""
        if cls._instance is None:
            cls._instance = super(ModelPredictor, cls).__new__(cls)
            cls._instance._load_model()
        return cls._instance
    
    def _load_model(self):
        """Load the trained model and scaler from disk."""
        if joblib is None:
            print("Warning: joblib (and required ML deps) not installed; model cannot be loaded.")
            return False
        try:
            model_path = settings.TRAINED_MODEL_PATH
            scaler_path = settings.SCALER_PATH
            
            if not Path(model_path).exists():
                print(f"Warning: Model file not found at {model_path}")
                return False
            
            self._model = joblib.load(model_path)
            
            if Path(scaler_path).exists():
                self._scaler = joblib.load(scaler_path)
            
            # Try to read model info to determine best model name
            try:
                info_path = Path(model_path).parent / 'model_info.txt'
                if info_path.exists():
                    with open(info_path, 'r') as f:
                        content = f.read()
                        for line in content.split('\n'):
                            if 'Best Model:' in line:
                                self._best_model_name = line.split(':', 1)[1].strip().lower()
            except:
                self._best_model_name = 'random_forest'
            
            return True
        except Exception as e:
            print(f"Error loading model: {e}")
            return False
    
    def predict(self, attendance, quiz_score, assignment_score, midterm_exam):
        """
        Make a prediction for given student features.
        
        Args:
            attendance (float): Attendance percentage (0-100)
            quiz_score (float): Average quiz score (0-100)
            assignment_score (float): Average assignment score (0-100)
            midterm_exam (float): Midterm exam score (0-100)
        
        Returns:
            float: Predicted final grade (0-100), or None if model not available
        """
        if self._model is None:
            return None
        if np is None:
            print("Error: numpy not available; cannot format input for prediction.")
            return None
        
        try:
            # Prepare input data
            input_data = np.array([[attendance, quiz_score, assignment_score, midterm_exam]])
            
            # Use scaler if available and using linear regression
            if self._scaler and self._best_model_name == 'linear_regression':
                input_data = self._scaler.transform(input_data)
            
            # Make prediction
            prediction = self._model.predict(input_data)[0]
            
            # Ensure prediction is within valid range
            prediction = max(0, min(100, prediction))
            
            return float(prediction)
        except Exception as e:
            print(f"Error making prediction: {e}")
            return None
    
    @property
    def is_available(self):
        """Check if model is available."""
        return self._model is not None


def get_performance_status(grade):
    """
    Determine student performance status based on predicted grade.
    
    Args:
        grade (float): Predicted final grade
    
    Returns:
        str: Performance status
    """
    if grade >= 90:
        return 'Excellent'
    elif grade >= 80:
        return 'Good'
    elif grade >= 70:
        return 'Fair'
    else:
        return 'Needs Improvement'


def get_performance_color(status):
    """
    Get color code for performance status.
    
    Args:
        status (str): Performance status
    
    Returns:
        str: Bootstrap color class
    """
    colors = {
        'Excellent': 'success',
        'Good': 'primary',
        'Fair': 'warning',
        'Needs Improvement': 'danger'
    }
    return colors.get(status, 'secondary')
