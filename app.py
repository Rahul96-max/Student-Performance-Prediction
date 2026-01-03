import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("student_performance_model.pkl")

st.title("Student Performance Prediction App")
st.write("Predict final student grade (G3) using Machine Learning")

# User inputs
age = st.number_input("Age", min_value=10, max_value=25)
studytime = st.number_input("Study Time (1–4)", min_value=1, max_value=4)
failures = st.number_input("Number of Past Failures", min_value=0, max_value=4)
absences = st.number_input("Number of Absences", min_value=0, max_value=100)
G1 = st.number_input("Grade 1 (G1)", min_value=0, max_value=20)
G2 = st.number_input("Grade 2 (G2)", min_value=0, max_value=20)

# Create input dataframe
input_data = pd.DataFrame({
    "age": [age],
    "studytime": [studytime],
    "failures": [failures],
    "absences": [absences],
    "G1": [G1],
    "G2": [G2]
})

# Prediction
if st.button("Predict Final Grade"):
    prediction = model.predict(input_data)
    st.success(f"Predicted Final Grade (G3): {round(prediction[0], 2)}")
