import joblib
import os

def load_attrition_model():
    # Path to your model inside the ml-model folder
    model_path = os.path.join("..", "ml-model", "attrition_model.pkl")
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found at {model_path}. Please run your training script first.")
    
    model = joblib.load(model_path)
    return model