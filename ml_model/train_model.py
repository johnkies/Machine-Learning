"""
Machine Learning model training script for grade prediction.
Includes Linear Regression, Random Forest, and Decision Tree models.
"""
try:
    import numpy as np
    import pandas as pd
    from sklearn.model_selection import train_test_split
    from sklearn.preprocessing import StandardScaler
    from sklearn.linear_model import LinearRegression
    from sklearn.ensemble import RandomForestRegressor
    from sklearn.tree import DecisionTreeRegressor
    from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
    import joblib
except Exception as e:
    raise ImportError(
        "Required data science packages are not installed. "
        "Install numpy, pandas, scikit-learn, and joblib (pip install -r requirements.txt)."
    ) from e
import os
from pathlib import Path

# Define feature names
FEATURE_NAMES = ['attendance', 'quiz_score', 'assignment_score', 'midterm_exam']
TARGET_NAME = 'final_grade'


class GradePredictionModel:
    """Main class for training and managing grade prediction models."""
    
    def __init__(self, model_dir='ml_model'):
        """Initialize the model handler."""
        self.model_dir = Path(model_dir)
        self.model_dir.mkdir(exist_ok=True)
        
        self.models = {
            'linear_regression': None,
            'random_forest': None,
            'decision_tree': None
        }
        self.scaler = None
        self.best_model = None
        self.best_model_name = None
        self.model_scores = {}
    
    def load_sample_data(self):
        """
        Load or generate sample training data.
        Returns a pandas DataFrame with student performance data.
        """
        # Generate synthetic student data for demonstration
        np.random.seed(42)
        
        n_samples = 200  # Number of student records
        
        data = {
            'attendance': np.random.uniform(50, 100, n_samples),
            'quiz_score': np.random.uniform(30, 100, n_samples),
            'assignment_score': np.random.uniform(40, 100, n_samples),
            'midterm_exam': np.random.uniform(20, 100, n_samples),
        }
        
        df = pd.DataFrame(data)
        
        # Create realistic final grades based on inputs
        # Weight: Attendance (10%), Quiz (20%), Assignment (30%), Midterm (40%)
        df['final_grade'] = (
            df['attendance'] * 0.10 +
            df['quiz_score'] * 0.20 +
            df['assignment_score'] * 0.30 +
            df['midterm_exam'] * 0.40 +
            np.random.normal(0, 2, n_samples)  # Add some noise
        )
        
        # Ensure grades are within 0-100 range
        df['final_grade'] = df['final_grade'].clip(0, 100)
        
        return df
    
    def preprocess_data(self, df):
        """
        Preprocess the data for model training.
        """
        # Separate features and target
        X = df[FEATURE_NAMES]
        y = df[TARGET_NAME]
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Initialize and fit scaler on training data
        self.scaler = StandardScaler()
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        return X_train_scaled, X_test_scaled, y_train, y_test, X_train, X_test
    
    def train_models(self, df=None):
        """Train all three models."""
        if df is None:
            df = self.load_sample_data()
        
        print("Loading and preprocessing data...")
        X_train_scaled, X_test_scaled, y_train, y_test, X_train, X_test = self.preprocess_data(df)
        
        print("\n" + "="*60)
        print("TRAINING MACHINE LEARNING MODELS")
        print("="*60)
        
        # 1. Linear Regression
        print("\n1. Training Linear Regression...")
        lr_model = LinearRegression()
        lr_model.fit(X_train_scaled, y_train)
        self.models['linear_regression'] = lr_model
        
        lr_train_score = lr_model.score(X_train_scaled, y_train)
        lr_test_score = lr_model.score(X_test_scaled, y_test)
        lr_pred = lr_model.predict(X_test_scaled)
        lr_mse = mean_squared_error(y_test, lr_pred)
        lr_rmse = np.sqrt(lr_mse)
        lr_mae = mean_absolute_error(y_test, lr_pred)
        lr_r2 = r2_score(y_test, lr_pred)
        
        self.model_scores['linear_regression'] = {
            'train_score': lr_train_score,
            'test_score': lr_test_score,
            'mse': lr_mse,
            'rmse': lr_rmse,
            'mae': lr_mae,
            'r2': lr_r2
        }
        
        print(f"   Linear Regression - Train R²: {lr_train_score:.4f}, Test R²: {lr_test_score:.4f}")
        print(f"   RMSE: {lr_rmse:.4f}, MAE: {lr_mae:.4f}")
        
        # 2. Random Forest
        print("\n2. Training Random Forest Regressor...")
        rf_model = RandomForestRegressor(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            n_jobs=-1
        )
        rf_model.fit(X_train, y_train)  # Random Forest doesn't require scaling
        self.models['random_forest'] = rf_model
        
        rf_train_score = rf_model.score(X_train, y_train)
        rf_test_score = rf_model.score(X_test, y_test)
        rf_pred = rf_model.predict(X_test)
        rf_mse = mean_squared_error(y_test, rf_pred)
        rf_rmse = np.sqrt(rf_mse)
        rf_mae = mean_absolute_error(y_test, rf_pred)
        rf_r2 = r2_score(y_test, rf_pred)
        
        self.model_scores['random_forest'] = {
            'train_score': rf_train_score,
            'test_score': rf_test_score,
            'mse': rf_mse,
            'rmse': rf_rmse,
            'mae': rf_mae,
            'r2': rf_r2
        }
        
        print(f"   Random Forest - Train R²: {rf_train_score:.4f}, Test R²: {rf_test_score:.4f}")
        print(f"   RMSE: {rf_rmse:.4f}, MAE: {rf_mae:.4f}")
        
        # 3. Decision Tree
        print("\n3. Training Decision Tree Regressor...")
        dt_model = DecisionTreeRegressor(
            max_depth=10,
            random_state=42
        )
        dt_model.fit(X_train, y_train)
        self.models['decision_tree'] = dt_model
        
        dt_train_score = dt_model.score(X_train, y_train)
        dt_test_score = dt_model.score(X_test, y_test)
        dt_pred = dt_model.predict(X_test)
        dt_mse = mean_squared_error(y_test, dt_pred)
        dt_rmse = np.sqrt(dt_mse)
        dt_mae = mean_absolute_error(y_test, dt_pred)
        dt_r2 = r2_score(y_test, dt_pred)
        
        self.model_scores['decision_tree'] = {
            'train_score': dt_train_score,
            'test_score': dt_test_score,
            'mse': dt_mse,
            'rmse': dt_rmse,
            'mae': dt_mae,
            'r2': dt_r2
        }
        
        print(f"   Decision Tree - Train R²: {dt_train_score:.4f}, Test R²: {dt_test_score:.4f}")
        print(f"   RMSE: {dt_rmse:.4f}, MAE: {dt_mae:.4f}")
        
        # Determine best model
        print("\n" + "="*60)
        print("MODEL COMPARISON")
        print("="*60)
        
        best_test_score = max(
            self.model_scores['linear_regression']['test_score'],
            self.model_scores['random_forest']['test_score'],
            self.model_scores['decision_tree']['test_score']
        )
        
        for model_name, scores in self.model_scores.items():
            print(f"\n{model_name.upper()}:")
            print(f"  Test R² Score: {scores['test_score']:.4f}")
            print(f"  RMSE: {scores['rmse']:.4f}")
            print(f"  MAE: {scores['mae']:.4f}")
            print(f"  Training Samples: {len(X_train)}")
            
            if scores['test_score'] == best_test_score:
                self.best_model_name = model_name
                self.best_model = self.models[model_name]
                print(f"  [BEST MODEL]")
        
        print("\n" + "="*60)
        print(f"Selected Best Model: {self.best_model_name.upper()}")
        print("="*60 + "\n")
        
        return self.models, self.model_scores
    
    def save_models(self):
        """Save trained models and scaler to disk."""
        print("Saving models...")
        
        # Save individual models
        for model_name, model in self.models.items():
            if model is not None:
                model_path = self.model_dir / f'{model_name}.joblib'
                joblib.dump(model, model_path)
                print(f"Saved: {model_path}")
        
        # Save best model
        if self.best_model is not None:
            best_model_path = self.model_dir / 'trained_model.joblib'
            joblib.dump(self.best_model, best_model_path)
            print(f"Saved: {best_model_path}")
        
        # Save scaler
        if self.scaler is not None:
            scaler_path = self.model_dir / 'scaler.joblib'
            joblib.dump(self.scaler, scaler_path)
            print(f"Saved: {scaler_path}")
        
        # Save model info
        info_path = self.model_dir / 'model_info.txt'
        with open(info_path, 'w') as f:
            f.write("Grade Prediction Model Information\n")
            f.write("="*50 + "\n\n")
            f.write(f"Best Model: {self.best_model_name}\n\n")
            f.write("Model Scores:\n")
            for model_name, scores in self.model_scores.items():
                f.write(f"\n{model_name}:\n")
                for metric, value in scores.items():
                    f.write(f"  {metric}: {value:.4f}\n")
        
        print(f"Saved: {info_path}")
    
    def load_models(self):
        """Load trained models from disk."""
        print("Loading models...")
        
        best_model_path = self.model_dir / 'trained_model.joblib'
        scaler_path = self.model_dir / 'scaler.joblib'
        
        if best_model_path.exists():
            self.best_model = joblib.load(best_model_path)
            print(f"Loaded: {best_model_path}")
        else:
            print(f"Model not found: {best_model_path}")
            return False
        
        if scaler_path.exists():
            self.scaler = joblib.load(scaler_path)
            print(f"Loaded: {scaler_path}")
        else:
            print(f"Scaler not found: {scaler_path}")
            return False
        
        return True
    
    def predict(self, attendance, quiz_score, assignment_score, midterm_exam):
        """Make a prediction for a single student."""
        if self.best_model is None:
            print("Error: Model not loaded. Please train or load a model first.")
            return None
        
        # Prepare input data
        input_data = np.array([[attendance, quiz_score, assignment_score, midterm_exam]])
        
        # Use scaler if using Linear Regression
        if self.best_model_name == 'linear_regression':
            input_data_scaled = self.scaler.transform(input_data)
            prediction = self.best_model.predict(input_data_scaled)[0]
        else:
            prediction = self.best_model.predict(input_data)[0]
        
        # Ensure prediction is within valid range
        prediction = max(0, min(100, prediction))
        
        return prediction


def train_and_save_model():
    """Main function to train and save the model."""
    print("\n" + "="*60)
    print("GRADE PREDICTION MODEL TRAINING")
    print("="*60 + "\n")
    
    # Initialize model
    model_handler = GradePredictionModel(model_dir='ml_model')
    
    # Load data
    df = model_handler.load_sample_data()
    print(f"Loaded dataset with {len(df)} student records")
    print(f"Features: {', '.join(FEATURE_NAMES)}")
    print(f"Target: {TARGET_NAME}\n")
    
    # Train models
    models, scores = model_handler.train_models(df)
    
    # Save models
    model_handler.save_models()
    
    print("\nModel training and saving completed successfully!")
    print("\nYou can now use these models for predictions in Django.")


if __name__ == '__main__':
    train_and_save_model()
