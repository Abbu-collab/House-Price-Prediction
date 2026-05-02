import streamlit as st
import joblib
import pandas as pd

# Load model
model = joblib.load("models/house_price_model.pkl")

st.title("🏠 House Price Prediction App")

st.write("Enter house details:")

# Inputs
area = st.number_input("Area (sq ft)", 500, 5000, 1500)
bedrooms = st.number_input("Bedrooms", 1, 5, 3)
bathrooms = st.number_input("Bathrooms", 1, 4, 2)
age = st.number_input("Age of Property", 0, 30, 10)

# Predict
if st.button("Predict Price"):
    input_data = pd.DataFrame({
        "area": [area],
        "bedrooms": [bedrooms],
        "bathrooms": [bathrooms],
        "age": [age]
    })

    prediction = model.predict(input_data)[0]

    st.success(f"Predicted Price: ₹ {int(prediction):,}")