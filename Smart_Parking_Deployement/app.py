import streamlit as st
import pandas as pd
import joblib
from datetime import datetime
from pathlib import Path

# Load saved models
BASE_DIR = Path(__file__).resolve().parent

parking_models = joblib.load(BASE_DIR / "parking_prediction_models.pkl")
parking_facilities = joblib.load(BASE_DIR / "parking_facilities.pkl")
classification_model = parking_models["classification_model"]
regression_model = parking_models["regression_model"]
st.set_page_config(
    page_title="Smart Parking Prediction",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Smart Parking Prediction System")

st.write(
    "Predict future parking congestion and occupancy "
    "using Machine Learning."
)

st.divider()
st.subheader("Enter Parking Details")

col1, col2 = st.columns(2)

with col1:
    facility = st.selectbox(
        "Select Parking Facility",
        parking_facilities
    )

    capacity = st.number_input(
        "Total Parking Capacity",
        min_value=1,
        value=500
    )

    occupancy = st.number_input(
        "Currently Occupied Spaces",
        min_value=0,
        max_value=int(capacity),
        value=100
    )

with col2:
    selected_date = st.date_input(
        "Select Date"
    )

    selected_time = st.time_input(
        "Select Time"
    )

    predict_button = st.button(
        "Predict Parking Status",
        type="primary"
    )
if predict_button:

    occupancy_pct = (occupancy / capacity) * 100

    prediction_datetime = datetime.combine(
        selected_date,
        selected_time
    )

    hour = prediction_datetime.hour
    day = prediction_datetime.day
    month = prediction_datetime.month
    day_of_week = prediction_datetime.weekday()

    is_weekend = 1 if day_of_week in [5, 6] else 0

    input_data = pd.DataFrame({
        "SystemCodeNumber": [facility],
        "Capacity": [capacity],
        "Occupancy_Pct": [occupancy_pct],
        "Hour": [hour],
        "Day": [day],
        "Month": [month],
        "DayOfWeek": [day_of_week],
        "IsWeekend": [is_weekend]
    })

    # Classification prediction
    congestion = classification_model.predict(input_data)[0]

    # Regression prediction
    future_occupancy = regression_model.predict(input_data)[0]

    st.divider()
    st.subheader("Prediction Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Predicted Congestion",
            congestion
        )

    with col2:
        st.metric(
            "Predicted Future Occupancy",
            f"{future_occupancy:.2f}%"
        )

    st.success("Predictions generated successfully!")