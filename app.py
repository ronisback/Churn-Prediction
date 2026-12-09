import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from joblib import load


logistic_model = load("G:/Customer Churn Prediction/customer_churn_prediction/Models/logistic_model.pkl")
rf_model = load("G:/Customer Churn Prediction/customer_churn_prediction/Models/rf_model.pkl")
xgb_model = load("G:/Customer Churn Prediction/customer_churn_prediction/Models/xgb_model.pkl")

tab1, tab2 = st.tabs(["Prediction", "Model Insights"])
preprocessor = rf_model.named_steps["preprocessor"]
rf_classifier = rf_model.named_steps["rf"]

st.title("Customer Churn Prediction App")
st.write("Enter customer details to predict churn probability")

gender = st.selectbox("Gender", ["Male", "Female"])
senior = st.selectbox("Senior Citizen", [0, 1])
partner = st.selectbox("Partner", ["Yes", "No"])
dependents = st.selectbox("Dependents", ["Yes", "No"])
tenure = st.slider("Tenure (Months)", 0, 72)
phoneservice = st.selectbox("Phone Service", ["Yes", "No"])
multiplelins = st.selectbox("Multiple Lines", ["Yes", "No", "No phone service"])
internet = st.selectbox("Internet Service", ["DSL", "Fiber optic", "No"])
oninesecurity = st.selectbox("Online Securiy", ["Yes", "No", "No internet service"])
oninebackup = st.selectbox("Online Backup", ["Yes", "No", "No internet service"])
deviceprotection = st.selectbox("Device Protection", ["Yes", "No", "No internet service"])
techsupport = st.selectbox("Tech Support", ["Yes", "No", "No internet service"])
streamingtv = st.selectbox("Streaming TV", ["Yes", "No", "No internet service"])
streamingmovies = st.selectbox("Streaming Movies", ["Yes", "No", "No internet service"])

contract = st.selectbox("Contract", ["Month-to-month", "One year", "Two year"])
paperless = st.selectbox("Paperless Billing", ["Yes", "No"])

payment = st.selectbox("Payment Method", ["Electronic Check", "Mailed Check", "Bank Transfer (automatic)", "Credit Card (automatic)"])

monthly = st.number_input("Monthly Charges", 0.0, 200.0)
total = st.number_input("Total Charges", 0.0, 10000.0)

data = pd.DataFrame(
    {
        "gender":[gender],
        "SeniorCitizen":[senior],
        "Partner":[partner],
        "Dependents":[dependents],
        "tenure":[tenure],
        "PhoneService":[phoneservice],
        "MultipleLines":[multiplelins],
        "InternetService":[internet],
        "OnlineSecurity":[oninesecurity],
        "OnlineBackup":[oninebackup],
        "DeviceProtection":[deviceprotection],
        "TechSupport":[techsupport],
        "StreamingTV":[streamingtv],
        "StreamingMovies":[streamingmovies],
        "Contract":[contract],
        "PaperlessBilling":[paperless],
        "PaymentMethod":[payment],
        "MonthlyCharges":[monthly],
        "TotalCharges":[total]
    }
)

X_transformed = preprocessor.transform(data)
feature_names = preprocessor.get_feature_names_out()
X_transformed_df = pd.DataFrame(
    X_transformed,
    columns=feature_names
)

model = rf_model

if st.button("Predict Churn"):
    prob = model.predict_proba(data)[0][1]
    st.metric("Churn Probability", f"{prob*100}%")
    st.progress(float(prob))

    if prob > 0.6:
        st.error("High Risk Customer")
    elif prob > 0.3:
        st.warning("Medium Risk Customer")
    else:
        st.success("Low Risk Customer")