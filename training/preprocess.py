import pandas as pd
import joblib

from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.impute import SimpleImputer

# =========================
# Load Dataset
# =========================

dataset_path = "../aihealtcare-dataset/raw/disease_dataset_1000.csv"

df = pd.read_csv(dataset_path)

print("Dataset Loaded Successfully!")

# =========================
# Missing Value Handling
# =========================

num_cols = df.select_dtypes(include=['int64', 'float64']).columns
cat_cols = df.select_dtypes(include=['object']).columns

num_imputer = SimpleImputer(strategy='mean')
df[num_cols] = num_imputer.fit_transform(df[num_cols])

cat_imputer = SimpleImputer(strategy='most_frequent')
df[cat_cols] = cat_imputer.fit_transform(df[cat_cols])

# =========================
# Label Encoding
# =========================

label_encoders = {}

for col in cat_cols:
    encoder = LabelEncoder()
    df[col] = encoder.fit_transform(df[col])

    label_encoders[col] = encoder

# Save label encoders
joblib.dump(label_encoders, "../models/label_encoder.pkl")

print("Label Encoder Saved!")

# =========================
# Feature Scaling
# =========================

scaler = StandardScaler()

df[num_cols] = scaler.fit_transform(df[num_cols])

# Save scaler
joblib.dump(scaler, "../models/scaler.pkl")

print("Scaler Saved!")

# =========================
# Save Preprocessed Dataset
# =========================

df.to_csv(
    "../aihealtcare-dataset/raw/preprocessed_dataset.csv",
    index=False
)

print("Preprocessing Completed Successfully!")