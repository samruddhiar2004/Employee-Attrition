from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import pandas as pd
import joblib
import os
import numpy as np
from contextlib import asynccontextmanager

# Global variables for model, columns, and baseline averages
model = None
model_columns = None
dataset_averages = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load the ML model and supportive files
    global model, model_columns, dataset_averages
    MODEL_PATH = os.path.join("..", "ml-model", "attrition_model.pkl")
    COLUMNS_PATH = os.path.join("..", "ml-model", "model_columns.pkl")
    AVG_PATH = os.path.join("..", "ml-model", "dataset_averages.pkl")
    
    model = joblib.load(MODEL_PATH)
    model_columns = joblib.load(COLUMNS_PATH)
    dataset_averages = joblib.load(AVG_PATH)
    print("Model, columns, and averages loaded successfully for Explainable AI & Charts.")
    yield
    # Clean up resources if needed
    model = None
    model_columns = None
    dataset_averages = None

app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Vastly reduced input model based on Feature Selection
class EmployeeInput(BaseModel):
    Age: int = Field(..., ge=18, le=100, description="Age must be between 18 and 100")
    MonthlyIncome: int = Field(..., ge=1000)
    OverTime: str
    TotalWorkingYears: int = Field(..., ge=0, le=80)
    YearsAtCompany: int = Field(..., ge=0, le=80)
    DistanceFromHome: int = Field(..., ge=0, le=200, description="Distance from home in miles")
    EnvironmentSatisfaction: int = Field(..., ge=1, le=4)
    JobSatisfaction: int = Field(..., ge=1, le=4)
    JobLevel: int = Field(..., ge=1, le=5)
    JobRole: str

# Retention Strategy Mapping
RETENTION_STRATEGIES = {
    "Age": "Check if age-related health advantages or retirement planning support is needed.",
    "DistanceFromHome": "Offer remote work options, flexible hours, or commuter benefits to reduce travel stress.",
    "EnvironmentSatisfaction": "Improve workplace environment and team dynamics; initiate an anonymous survey to find specific issues.",
    "JobLevel": "Provide clear paths for career advancement and mentorship programs.",
    "JobRole": "Evaluate job fit. Consider a lateral move if they feel stagnant in their current role.",
    "JobSatisfaction": "Conduct a 1-on-1 skip-level meeting to identify and resolve specific pain points in their daily routine.",
    "MonthlyIncome": "Review compensation against current market rates for a potential off-cycle adjustment.",
    "OverTime": "Reduce mandatory overtime immediately and strongly enforce a healthy work-life balance.",
    "TotalWorkingYears": "Acknowledge their extensive experience; provide leadership or mentoring opportunities to keep them engaged.",
    "YearsAtCompany": "Celebrate their tenure milestones and refresh their current role responsibilities to prevent burnout."
}

@app.post("/predict")
def predict_attrition(data: EmployeeInput):
    input_dict = data.model_dump() # Updated for pydantic v2 if needed, but dict() works too. Let's use dict() for safety
    # Wait, earlier code was data.dict()
    input_dict = data.dict()
    input_df = pd.DataFrame([input_dict])
    
    # Matching the preprocessing from train.py
    input_df['OverTime'] = input_df['OverTime'].apply(lambda x: 1 if x == 'Yes' else 0)
    input_df = pd.get_dummies(input_df)
    
    # Highly Optimized way to add missing cols with 0s and exact column order
    input_df = input_df.reindex(columns=model_columns, fill_value=0)
    
    # Get prediction
    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]
    
    # Explainable AI: Feature Importance
    importances = model.feature_importances_
    
    # Top absolute importances
    top_indices = np.argsort(importances)[::-1]
    
    # Get top 4 factors for this employee by matching largest global importances with this employee's non-zero/extreme values.
    top_factors = []
    seen_bases = set()
    
    for idx in top_indices:
        if len(top_factors) >= 4:
            break
            
        col_name = model_columns[idx]
        val = input_df.iloc[0, idx]
        
        if val > 0: # If the feature exists and is active for this employee
            base_name = col_name.split('_')[0] if '_' in col_name else col_name
            if base_name in seen_bases:
                continue
                
            seen_bases.add(base_name)
            
            # Find the original value before dummy encoding
            original_val = input_dict.get(base_name, "N/A")
            if base_name == "OverTime":
                original_val = "Yes" if val == 1 else "No"
                
            factor_data = {
                "feature": base_name,
                "value": str(original_val)
            }
            
            # If predicted to leave, map strategies to the top factors
            if prediction == 1 and base_name in RETENTION_STRATEGIES:
                factor_data["strategy"] = RETENTION_STRATEGIES[base_name]
                
            top_factors.append(factor_data)

    # Prepare Chart Data (Comparing User Input to Dataset Averages)
    chart_data = []
    metrics_to_chart = ['Age', 'TotalWorkingYears', 'YearsAtCompany', 'DistanceFromHome']
    for metric in metrics_to_chart:
        chart_data.append({
            "subject": metric,
            "Employee": input_dict.get(metric, 0),
            "Company Avg": round(dataset_averages.get(metric, 0), 1),
            "fullMark": max(input_dict.get(metric, 0) * 1.5, dataset_averages.get(metric, 0) * 1.5)
        })

    return {
        "attrition": "Yes" if prediction == 1 else "No",
        "probability": f"{round(probability * 100, 2)}%",
        "risk_score": float(probability),
        "top_factors": top_factors,
        "chart_data": chart_data
    }