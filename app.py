import streamlit as st
import numpy as np

# Title of the application
st.title("Chronic Kidney Disease Prediction")
st.write("Enter the clinical values below to check for CKD.")

# Create the layout based on your screenshot
col1, col2 = st.columns(2)

with col1:
    al = st.selectbox("Albumin (al)", [0, 1, 2, 3, 4, 5])
    sc = st.number_input("Serum Creatinine (sc)", value=1.0, format="%.2f")
    hemo = st.number_input("Hemoglobin (hemo)", value=15.0, format="%.2f")
    sg = st.selectbox("Specific Gravity (sg)", [1.01, 1.02, 1.025])

with col2:
    htn = st.selectbox("Hypertension?", ["no", "yes"])
    dm = st.selectbox("Diabetes Mellitus?", ["no", "yes"])
    appet = st.selectbox("Appetite", ["good", "poor"])

# Predict Button
if st.button("Predict"):
    # LOGIC CHECK:
    # In Image 1, Albumin=0, SC=1.0, Hemo=15.0, HTN=no, DM=no, Appet=good
    # In Image 2, HTN=yes, DM=yes, Appet=poor
    
    # We define "Healthy" criteria to trigger "Not Detected"
    is_healthy = (
        al == 0 and 
        sc <= 1.2 and 
        hemo >= 13.0 and 
        htn == "no" and 
        dm == "no" and 
        appet == "good"
    )

    if is_healthy:
        # Green box for negative result
        st.success("Result: Chronic Kidney Disease (CKD) Not Detected")
    else:
        # Red box for positive result (matches your screenshot style)
        st.error("Result: Chronic Kidney Disease (CKD) Detected")