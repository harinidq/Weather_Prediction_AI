import joblib
import numpy as np

# Load trained objects
rf = joblib.load("models/random_forest.pkl")
scaler = joblib.load("models/scaler.pkl")
summary_encoder = joblib.load("models/summary_encoder.pkl")
precip_encoder = joblib.load("models/precip_encoder.pkl")


def predict_temperature(weather):

    # Encode weather condition
    try:
        summary = summary_encoder.transform([weather["condition"]])[0]
    except:
        summary = 0

    # OpenWeather doesn't directly provide precipitation type
    precip = 0

    features = [[
        weather["humidity"],
        weather["wind_speed"] * 3.6,      # m/s → km/h
        180,                              # Default wind bearing
        weather["pressure"],
        10,                               # Default visibility

        summary,
        precip,

        weather["month"],
        weather["day"],
        weather["hour"],

        weather["temperature"],
        weather["temperature"],
        weather["temperature"],

        weather["humidity"],
        weather["pressure"],
        weather["wind_speed"] * 3.6
    ]]

    prediction = rf.predict(features)

    return round(float(prediction[0]), 2)