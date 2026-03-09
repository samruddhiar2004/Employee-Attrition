import pandas as pd
import joblib
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from imblearn.over_sampling import SMOTE
import numpy as np

# 1. Load the dataset
df = pd.read_csv('attrition.csv')

# 2. Drop columns that don't help the model or are being reduced for simplicity
# We want to keep ONLY the top ~10 most impactful features based on previous runs.
# Top features historically for this dataset: Age, MonthlyIncome, OverTime, TotalWorkingYears, 
# YearsAtCompany, DistanceFromHome, EnvironmentSatisfaction, JobSatisfaction, JobLevel, JobRole
features_to_keep = [
    'Age', 'MonthlyIncome', 'OverTime', 'TotalWorkingYears',
    'YearsAtCompany', 'DistanceFromHome', 'EnvironmentSatisfaction',
    'JobSatisfaction', 'JobLevel', 'JobRole', 'Attrition'
]

# Drop everything else
cols_to_drop = [col for col in df.columns if col not in features_to_keep]
df.drop(cols_to_drop, axis=1, inplace=True)

# 3. Convert text to numbers
# Target: Attrition (Yes/No -> 1/0)
le = LabelEncoder()
df['Attrition'] = le.fit_transform(df['Attrition'])

# Convert categories to separate columns (One-Hot Encoding)
df_final = pd.get_dummies(df)

# 4. Separate Features (X) and Target (y)
X = df_final.drop('Attrition', axis=1)
y = df_final['Attrition']

# 5. Split data (80% for training, 20% for testing)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 6. Fix data imbalance (SMOTE)
smote = SMOTE(random_state=42)
X_res, y_res = smote.fit_resample(X_train, y_train)

# 7. Train the Optimized Model
model = RandomForestClassifier(n_estimators=200, max_depth=12, min_samples_split=5, random_state=42)
model.fit(X_res, y_res)

# Cross Validation for metrics
cv_scores = cross_val_score(model, X_res, y_res, cv=5)
print(f"Cross-Validation Accuracy with Reduced Features: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")

# Calculate dataset averages for remaining numerical features to power the Frontend UI Charts
numerical_cols = ['Age', 'MonthlyIncome', 'TotalWorkingYears', 'YearsAtCompany', 'DistanceFromHome', 'EnvironmentSatisfaction', 'JobSatisfaction', 'JobLevel']
averages = df[numerical_cols].mean().to_dict()

# 8. Save the 'Brain', the 'Map' (columns), and the baseline Averages
joblib.dump(model, 'attrition_model.pkl')
joblib.dump(list(X.columns), 'model_columns.pkl')
joblib.dump(averages, 'dataset_averages.pkl')

print("Success: Minimized Feature Model files generated with baseline averages!")