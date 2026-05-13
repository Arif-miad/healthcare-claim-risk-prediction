import streamlit as st
import requests

st.set_page_config(page_title="Healthcare Disease Predictor", layout="centered")

st.title("🏥 Healthcare Disease Prediction System")
st.write("Enter patient symptoms to predict disease using ML API")

# =====================
# INPUT FIELDS
# =====================

fever = st.number_input("Fever (0 or 1)", 0, 1)
cough = st.number_input("Cough (0 or 1)", 0, 1)
headache = st.number_input("Headache (0 or 1)", 0, 1)
fatigue = st.number_input("Fatigue (0 or 1)", 0, 1)

# =====================
# PREDICT BUTTON
# =====================

if st.button("🔍 Predict Disease"):

    url = "http://127.0.0.1:5000/"

    data = {
        "fever": fever,
        "cough": cough,
        "headache": headache,
        "fatigue": fatigue
    }

    try:
        response = requests.post(url, json=data)

        if response.status_code == 200:
            result = response.json()
            st.success(f"Predicted Disease: {result['Predicted Disease']}")
        else:
            st.error("API Error occurred")

    except Exception as e:
        st.error(f"Connection Error: {e}")