import streamlit as st
import pandas as pd
import joblib as jl

model = jl.load('KNN_Heart.pkl')
scaler = jl.load('scaler.pkl')
expected_columns = jl.load('columns.pkl')

st.title("Heart Disease Prediction")
st.markdown("Take a quick test")

age = st.number_input("Age", 18, 100, 45)
sex = st.radio("Sex", ['M', 'F'], horizontal=True)
chest_pain = st.radio("Chest Pain Type", ['ATA', 'NAP', 'TA', 'ASY'], horizontal = True)
resting_bp = st.number_input("Resting Blood Pressure", 80,200,120)
cholesterol = st.number_input("Cholesterol", 100, 600, 200)
fasting_bs = st.radio("Fasting Blood Sugar > 120 mg/dl", ['No', 'Yes'], horizontal=True)
resting_ecg = st.radio("Resting ECG", ['Normal', 'ST', 'LVH'])
max_hr = st.number_input("Max Heart Rate", 60, 220, 150)
exercise_angina = st.radio("Exercise-induced Angina", ['No', 'Yes'], horizontal=True)
oldpeak = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)
st_slope = st.radio("ST Slope", ['Up', 'Flat', 'Down'])

fasting_bs = 1 if fasting_bs == "Yes" else 0
exercise_angina = "Y" if exercise_angina == "Yes" else "N"


if st.button("Predict"):
    raw_input = {
        'Age': age,
        'RestingBP': resting_bp,
        'Cholesterol': cholesterol,
        'FastingBS': fasting_bs,
        'MaxHR': max_hr,
        'Oldpeak': oldpeak,
        'Sex_' + sex: 1,
        'ChestPainType_' + chest_pain: 1,
        'RestingECG_' + resting_ecg: 1,
        'ExerciseAngina_' + exercise_angina: 1,
        'ST_Slope_' + st_slope: 1
    }
    input_df = pd.DataFrame([raw_input])
    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0
    
    input_df = input_df[expected_columns]
    scaled_input = scaler.transform(input_df)
    prediction = model.predict(scaled_input)[0]

    if prediction == 1:
        st.error("⚠️High Rish of Heart Disease")
    else:
        st.success("🟩Low Risk of Heart Disease")