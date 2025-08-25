# heart-disease-predictor
Heart Disease Prediction using Machine Learning and Streamlit | Includes EDA, preprocessing, model training, and deployment.

❤️ Heart Disease Prediction App

A Machine Learning project to predict the risk of heart disease using patient health data.
This project includes end-to-end workflow:

Exploratory Data Analysis (EDA)

Data preprocessing & feature engineering

Model training & evaluation

Deployment with Streamlit

->Dataset

The dataset contains patient health parameters such as age, blood pressure, cholesterol, fasting blood sugar, chest pain type, ECG results, exercise-induced angina, ST depression, and ST slope.

Target: 1 = Heart Disease, 0 = No Heart Disease

->Exploratory Data Analysis (EDA)

Checked for missing values and data balance

Visualized distribution of numerical features (Age, RestingBP, Cholesterol, MaxHR, Oldpeak)

Analyzed categorical features with count plots (Sex, Chest Pain Type, RestingECG, ST Slope, etc.)

Correlation heatmap to understand feature importance

->Preprocessing

One-hot encoding for categorical features

Feature scaling using StandardScaler

Created train-test split with stratify to preserve class balance

->Models Tried

Logistic Regression

K-Nearest Neighbors (KNN)

Naive Bayes

Decision Tree

Support Vector Machine (SVM)


->Deployment (Streamlit App)

User can input medical details through a simple UI

Data is processed (encoding + scaling)

Prediction displayed as:

🟩 Low Risk of Heart Disease

⚠️ High Risk of Heart Disease

🛠️ Tech Stack

Python (pandas, numpy, matplotlib, seaborn, scikit-learn)

Streamlit for app deployment

Joblib / Pickle for model & scaler saving
