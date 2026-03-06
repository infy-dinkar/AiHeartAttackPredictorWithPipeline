import streamlit as st
import pandas as pd
import pickle

# Load trained pipeline
model = pickle.load(open("model/heart_pipeline.pkl", "rb"))

st.title("Heart Disease Risk Prediction")

st.write("Enter Patient Clinical Information")

col1, col2 = st.columns(2)

with col1:
    Gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.slider("Age", 20, 90)
    education = st.selectbox("Education Level", [1,2,3,4])
    currentSmoker = st.selectbox("Current Smoker", [0,1])
    cigsPerDay = st.number_input("Cigarettes Per Day",0,50)
    BP_Meds = st.selectbox("BP Medication", [0,1])
    prevalentStroke = st.selectbox("Previous Stroke", [0,1])
    prevalentHyp = st.selectbox("Hypertension", [0,1])

with col2:
    diabetes = st.selectbox("Diabetes", [0,1])
    tot_cholesterol = st.number_input("Total Cholesterol")
    Systolic_BP = st.number_input("Systolic BP")
    Diastolic_BP = st.number_input("Diastolic BP")
    BMI = st.number_input("BMI")
    heartRate = st.number_input("Heart Rate")
    glucose = st.number_input("Glucose")

# Create dataframe
input_data = pd.DataFrame({

    "Gender":[Gender],
    "age":[age],
    "education":[education],
    "currentSmoker":[currentSmoker],
    "cigsPerDay":[cigsPerDay],
    "BP_Meds":[BP_Meds],
    "prevalentStroke":[prevalentStroke],
    "prevalentHyp":[prevalentHyp],
    "diabetes":[diabetes],
    "tot_cholesterol":[tot_cholesterol],
    "Systolic_BP":[Systolic_BP],
    "Diastolic_BP":[Diastolic_BP],
    "BMI":[BMI],
    "heartRate":[heartRate],
    "glucose":[glucose]

})

if st.button("Predict"):

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("High Risk of Heart Disease")

    else:
        st.success("Low Risk of Heart Disease")