🚀 Retainly AI: Employee Attrition Intelligence


Retainly AI is an end-to-end Machine Learning application designed to help HR departments predict employee turnover and understand the key drivers behind attrition. This project bridges the gap between a standalone ML model and a production-ready full-stack application.


🛠️ Tech Stack
Machine Learning: Python, Scikit-Learn, Pandas, NumPy

Imbalance Handling: SMOTE (Synthetic Minority Over-sampling Technique)

Backend: FastAPI, Uvicorn, Pydantic

Frontend: React.js (Vite), Axios, CSS3 (Purple Aesthetic)



🧠 Model Features
During development as a 3rd-year Computer Engineering student, I focused on solving real-world data challenges:

Class Imbalance: Handled the 84% vs 16% class split using SMOTE to ensure the model accurately identifies employees at risk of leaving.

Feature Importance: Identified that variables like OverTime, MonthlyIncome, and TotalWorkingYears are the highest predictors of attrition.

Serialization: Exported the trained Random Forest model using joblib for real-time inference.



📂 Project Structure
Plaintext
employee-attrition-system/
├── ml-model/       # Dataset, Training scripts, and Saved .pkl models
├── backend/        # FastAPI server logic and API endpoints
└── frontend/       # React dashboard with a clean purple UI



🚀 Getting Started


1. Run the Backend
Bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload


2. Run the Frontend
Bash
cd frontend
npm install
npm run dev
