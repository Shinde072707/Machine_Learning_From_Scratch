# Import Requirement Library 
import streamlit as st
import joblib
import numpy as np 
import pandas as pd

# Page Configuration
st.set_page_config(
    page_title="Student Score Prediction",
    page_icon="📚",
    layout="centered"
)

# Load trained ML model
model = joblib.load("models/model.pkl")

# Application Title 
st.title("📚 Student Score Prediction")

st.write(
    "Predict your examination score based on your study hours."
)


# Interactive Study Hours Slider

# User Input
st.subheader("⏱️ Select Your Study Hours")

study_hours = st.slider(
    "Adjust Study Hours",
    min_value=1.0,
    max_value=9.8,
    value=5.0,
    step=0.1
)

# Prediction Button
if st.button("Predict Score"):

    # Prepare input data
    input_data = pd.DataFrame({
        "Hours": [study_hours]
    })

    # Make prediction
    predictions = model.predict(input_data)

    # Display result
    st.success(
        f"Predicted Examination Score: {predictions[0]:.2f}"
    )