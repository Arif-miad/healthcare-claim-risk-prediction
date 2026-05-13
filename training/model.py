import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# =========================
# Load Preprocessed Dataset
# =========================

df = pd.read_csv(
    "../aihealtcare-dataset/raw/preprocessed_dataset.csv"
)

print("Dataset Loaded Successfully!")

# =========================
# Features & Target
# =========================

X = df.drop("disease", axis=1)

y = df["disease"]

# =========================
# Train Test Split
# =========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

print("Train Test Split Completed!")

# =========================
# Model Training
# =========================

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

print("Model Training Completed!")

# =========================
# Prediction
# =========================

y_pred = model.predict(X_test)

# =========================
# Evaluation
# =========================

accuracy = accuracy_score(y_test, y_pred)

print(f"\nAccuracy: {accuracy:.2f}")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# =========================
# Save Model
# =========================

joblib.dump(
    model,
    "../models/disease_model.pkl"
)

print("\nModel Saved Successfully!")