

---

```md
# 🏥 Healthcare Fraud Detection System (End-to-End AI Production Project)

![Python](https://img.shields.io/badge/Python-3.10-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![XGBoost](https://img.shields.io/badge/ML-XGBoost-orange)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)
![Status](https://img.shields.io/badge/Status-Production%20Ready-brightgreen)

---

## 🚀 Overview

An end-to-end **Machine Learning system** for detecting fraudulent healthcare insurance claims using structured tabular data.

This project demonstrates a complete **AI Engineering + MLOps workflow** including:

- Data preprocessing pipeline
- Machine learning model training
- FastAPI-based production API
- Streamlit interactive UI
- Deployment-ready architecture

---

## 🎯 Problem Statement

Healthcare insurance fraud leads to huge financial losses and inefficiencies in the healthcare system.

This system aims to:

- Detect fraudulent insurance claims
- Support automated decision-making for insurers
- Provide real-time prediction via API
- Enable easy user interaction through UI

---

## 🏗️ System Architecture

```

User (Streamlit UI)
↓
FastAPI Backend (/predict)
↓
Preprocessing Pipeline (preprocess.pkl)
↓
Trained ML Model (model.pkl)
↓
Prediction Output (Fraud / Not Fraud)

```

---

## 📁 Project Structure

```

fraud-detection-system/
│
├── app/
│   ├── main.py              # FastAPI backend
│   ├── schema.py            # Request validation (Pydantic)
│   ├── model.pkl            # Trained ML model
│   ├── preprocess.pkl       # Preprocessing pipeline
│
├── training/
│   ├── train.py             # Model training script
│   ├── preprocess.py        # Feature engineering pipeline
│
├── data/
│   ├── raw.csv              # Dataset
│
├── streamlit_app/
│   ├── app.py               # UI dashboard
│
├── utils/
│   ├── helper.py            # Utility functions
│
├── requirements.txt
├── Dockerfile
├── README.md

```

---

## 🛠️ Tech Stack

- Python 3.10
- Pandas, NumPy
- Scikit-learn
- XGBoost
- FastAPI
- Streamlit
- Joblib
- Docker (optional)

---

## 📊 Dataset Features

| Feature               | Description |
|----------------------|-------------|
| age                  | Patient age |
| insurance_type       | Govt / Private insurance |
| provider_specialty   | Medical specialty |
| prior_visits_12m     | Number of visits in last 12 months |
| claim_amount         | Insurance claim amount |
| is_fraud             | Target label (0 = Legit, 1 = Fraud) |

---

## ⚙️ Machine Learning Pipeline

### 1. Data Preprocessing
- Missing value handling
- One-Hot Encoding for categorical variables
- Feature scaling for numerical variables

### 2. Model Training
- Algorithm: **XGBoost Classifier**
- Train-test split validation
- Performance evaluation using classification metrics

### 3. Model Serialization
- Model saved using `joblib`
- Preprocessing pipeline saved for production consistency

---

## 📊 Model Performance

(Add your real metrics here after training)

- Accuracy: XX%
- Precision: XX%
- Recall: XX%
- F1 Score: XX%

---

## 🚀 FastAPI Endpoints

### 🔹 Health Check
```

GET /

```

### 🔹 Prediction API
```

POST /predict

````

---

### 📌 Request Example

```json
{
  "age": 45,
  "insurance_type": "govt",
  "provider_specialty": "cardiology",
  "prior_visits_12m": 3,
  "claim_amount": 12000
}
````

---

### 📌 Response Example

```json
{
  "fraud_prediction": 1
}
```

---

### 🔹 CURL Example

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
-H "Content-Type: application/json" \
-d '{
  "age": 45,
  "insurance_type": "govt",
  "provider_specialty": "cardiology",
  "prior_visits_12m": 3,
  "claim_amount": 12000
}'
```

---

## 🖥️ Streamlit Dashboard

The UI provides:

* Input form for user data
* Real-time fraud prediction
* API response visualization

---

## 🐳 Docker Support (Optional)

This project is Docker-ready for scalable deployment:

* FastAPI backend container
* Streamlit UI container
* Cloud deployment ready (AWS / Render)

---

## 📦 Installation

### 1. Clone Repository

```bash
git clone https://github.com/your-username/healthcare-fraud-detection.git
cd healthcare-fraud-detection
```

---

### 2. Create Environment (Anaconda)

```bash
conda create -n fraud_env python=3.10 -y
conda activate fraud_env
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

### Step 1: Train Model

```bash
cd training
python train.py
```

---

### Step 2: Start FastAPI Server

```bash
uvicorn app.main:app --reload
```

---

### Step 3: Run Streamlit App

```bash
streamlit run streamlit_app/app.py
```

---

## 💼 Business Impact

* Reduces financial losses from fraudulent claims
* Improves insurance verification process
* Enables real-time AI decision-making
* Automates fraud detection pipeline

---

## 🧠 Skills Demonstrated

* Machine Learning Engineering
* Feature Engineering
* Model Deployment (FastAPI)
* UI Development (Streamlit)
* MLOps fundamentals
* Production-grade system design

---

## 🔮 Future Improvements

* MLflow experiment tracking
* CI/CD pipeline (GitHub Actions)
* Cloud deployment (AWS / Render / Azure)
* PostgreSQL logging system
* SHAP explainability integration
* Real-time monitoring system

---



---



---

```


```
