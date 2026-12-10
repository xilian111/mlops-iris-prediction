import requests
import streamlit as st

API_URL = "http://server:8000"

st.title("Iris Flower Prediction")
st.write("Enter the measurements in centimeters.")

with st.form("prediction_form"):
    sepal_length = st.number_input(
        "Sepal length", min_value=0.1, value=5.1, step=0.1
    )
    sepal_width = st.number_input(
        "Sepal width", min_value=0.1, value=3.5, step=0.1
    )
    petal_length = st.number_input(
        "Petal length", min_value=0.1, value=1.4, step=0.1
    )
    petal_width = st.number_input(
        "Petal width", min_value=0.1, value=0.2, step=0.1
    )

    submitted = st.form_submit_button("Predict flower")

if submitted:
    payload = {
        "sepal_length": sepal_length,
        "sepal_width": sepal_width,
        "petal_length": petal_length,
        "petal_width": petal_width,
    }

    try:
        response = requests.post(
            f"{API_URL}/predict",
            json=payload,
            timeout=10,
        )
        response.raise_for_status()
        prediction = response.json()["prediction"]
        st.success(f"Predicted species: {prediction}")
    except requests.RequestException as error:
        st.error(f"Prediction request failed: {error}")