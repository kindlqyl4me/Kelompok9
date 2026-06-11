
import streamlit as st
import joblib
import numpy as np

model = joblib.load(
    'rain_prediction.joblib'
)

st.title(
    "Rain Prediction Indonesia"
)

temp = st.number_input(
    "Temperature"
)

humidity = st.number_input(
    "Humidity"
)

cloud = st.number_input(
    "Cloud Cover"
)

wind = st.number_input(
    "Wind Speed"
)

city = st.number_input(
    "City Code"
)

hour = st.number_input(
    "Hour"
)

if st.button("Predict"):

    data = np.array([
        [temp,
         humidity,
         cloud,
         wind,
         city,
         hour]
    ])

    result = model.predict(data)

    st.write(result[0])
