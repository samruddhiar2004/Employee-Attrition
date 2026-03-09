🚀 Retainly AI: Employee Attrition Intelligence


Retainly AI is an end-to-end Machine Learning application designed to help HR departments predict employee turnover and understand the key drivers behind attrition. This project bridges the gap between a standalone ML model and a production-ready full-stack application.


🛠️ Tech Stack
Machine Learning: Python, Scikit-Learn, Pandas, NumPy

Imbalance Handling: SMOTE (Synthetic Minority Over-sampling Technique)

Backend: FastAPI, Uvicorn, Pydantic

Frontend: React.js (Vite), Axios, CSS3 (Light Purple Aesthetic)



🧠 Model Features
During development, I focused on solving real-world data challenges common in HR analytics:

Class Imbalance: Handled the 84% vs 16% class split using SMOTE to ensure the model accurately identifies employees at risk of leaving rather than just guessing the majority class.

Feature Importance: The model identifies that variables like OverTime, MonthlyIncome, and TotalWorkingYears are the highest predictors of attrition.

Serialization: Exported the trained Random Forest model using joblib for real-time inference in the production environment.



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

3. Run the Frontend
Bash
cd frontend
npm install
npm run dev

📊 Project Background

As a 3rd-year Computer Engineering student, I built this project to demonstrate the complete lifecycle of an AI product—from data exploration and handling class imbalance to building a responsive UI and deploying a REST API.

💡 Final Step
After you paste this into your README.md, run these commands in your terminal to update your GitHub:

git add README.md

git commit -m "Added professional README content"

git push origin main
