import streamlit as st
import joblib

# Load the trained model
model = joblib.load("marks_prediction_model.pkl")

# App title
st.title("Student Marks Prediction")

st.write(
    "This app predicts student marks based on the number of hours studied."
)

# User input
hours = st.number_input(
    "Enter the number of hours studied:",
    min_value=0.0,
    max_value=50.0,
    step=0.5
)

# Prediction
if st.button("Predict"):
    prediction = model.predict([[hours]])

    st.success(
        f"Predicted marks for studying {hours} hours: {prediction[0]:.2f}"
    )