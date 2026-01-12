import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from sklearn.metrics import accuracy_score, f1_score
# Surpress any warnings:
def warn(*args, **kwargs):
    pass
import warnings
warnings.warn = warn

# ---------------------------
# Load dataset
# ---------------------------
file_path = "Customer_support_data_encoded.csv"
df = pd.read_csv(file_path)

# Define target (CSAT Score) and features

target = "CSAT Score"
X = df.drop(columns=[target])
y = df[target]

# ---------------------------
# Scale features
# ---------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ---------------------------
# Define models to test
# ---------------------------
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000, multi_class="multinomial"),
    "Random Forest": RandomForestClassifier(n_estimators=200, random_state=42),
    "XGBoost":XGBClassifier(n_estimators=10, use_label_encoder=False, eval_metric="logloss", random_state=42),
    "LightGBM": LGBMClassifier(n_estimators=10, random_state=42)
}

# ---------------------------
# Evaluate models with cross-validation
# ---------------------------
results = {}

for name, model in models.items():
    acc = cross_val_score(model, X_scaled, y, cv=3, scoring="accuracy").mean()
    f1 = cross_val_score(model, X_scaled, y, cv=5, scoring="f1_macro").mean()
    results[name] = {"Accuracy": acc, "F1 Score": f1}

# Convert results to DataFrame
results_df = pd.DataFrame(results).T.sort_values(by="Accuracy", ascending=False)

print("✅ Model Comparison Results:")
print(results_df)


    
