import json
import joblib
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Surge Multiplier Prediction")


@st.cache_resource
def load():
    with open("member5_outputs/model_metadata.json") as f:
        meta = json.load(f)
    return joblib.load("member5_outputs/best_model_pipeline.joblib"), meta


model, meta = load()
places = meta["categories"]["source"]
rides = meta["categories"]["name"]

st.title("Lyft Surge Multiplier Prediction")
st.write(f"Model: {meta['best_model']} (test RMSE = {meta['test_metrics']['Test RMSE']:.4f})")

c1, c2 = st.columns(2)
source = c1.selectbox("Pickup location", places)
destination = c2.selectbox("Destination", places, index=4)
ride = c1.selectbox("Ride type", rides, index=rides.index("Lyft"))
distance = c2.number_input("Distance (miles)", 0.1, 8.0, 2.0, 0.1)
date = c1.date_input("Date", pd.Timestamp("2018-12-10"))
hour = c2.slider("Hour", 0, 23, 8)

st.subheader("Weather")
w1, w2 = st.columns(2)
temp = w1.slider("Temperature (F)", 19.0, 56.0, 40.0)
clouds = w2.slider("Clouds (0-1)", 0.0, 1.0, 0.7)
rain = w1.slider("Rain (inches per hour)", 0.0, 0.8, 0.0, 0.01)
humidity = w2.slider("Humidity (0-1)", 0.4, 1.0, 0.75)
pressure = w1.slider("Pressure (mbar)", 988.0, 1036.0, 1010.0)
wind = w2.slider("Wind (mph)", 0.0, 19.0, 6.0)

if st.button("Predict", type="primary"):
    row = {"distance": distance, "hour": hour,
           "hour_sin": np.sin(2 * np.pi * hour / 24), "hour_cos": np.cos(2 * np.pi * hour / 24),
           "day_of_week": date.weekday(), "is_weekend": int(date.weekday() >= 5),
           "month": date.month, "is_shared": int(ride == "Shared"), "temp": temp,
           "clouds": clouds, "pressure": pressure, "rain": rain, "humidity": humidity,
           "wind": wind, "source": source, "destination": destination, "name": ride}
    X = pd.DataFrame([row])[meta["numeric_features"] + meta["categorical_features"]]
    pred = float(np.clip(model.predict(X)[0], 1.0, 3.0))
    st.metric("Predicted surge multiplier", f"{pred:.3f}x")
