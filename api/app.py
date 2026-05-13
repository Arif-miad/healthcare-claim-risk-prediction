from flask import Flask, request, jsonify
import joblib
import pandas as pd

# =========================
# Load Model
# =========================

model = joblib.load("../models/disease_model.pkl")

# =========================
# Create Flask App
# =========================

app = Flask(__name__)

# =========================
# Home Route
# =========================

@app.route("/")
def home():
    return "Healthcare Disease Prediction API Running!"

# =========================
# Prediction Route
# =========================

@app.route("/predict", methods=["POST"])
def predict():

    data = request.json

    input_data = pd.DataFrame([data])

    prediction = model.predict(input_data)

    return jsonify({
        "Predicted Disease": str(prediction[0])
    })

# =========================
# Run API
# =========================

if __name__ == "__main__":
    app.run(debug=True)