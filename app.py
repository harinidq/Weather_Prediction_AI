from flask import Flask, render_template, request
import joblib
import pandas as pd

from api_weather import get_weather

app = Flask(__name__)

# Load trained model
model = joblib.load("models/random_forest.pkl")

# Load encoders
summary_encoder = joblib.load("models/summary_encoder.pkl")
precip_encoder = joblib.load("models/precip_encoder.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    city = request.form["city"]

    weather = get_weather(city)

    if weather is None:
        return render_template(
            "index.html",
            error="City not found!"
        )

    try:
        summary = summary_encoder.transform([weather["condition"]])[0]
    except:
        summary = 0

    try:
        precip = precip_encoder.transform(["rain"])[0]
    except:
        precip = 0

    data = pd.DataFrame([{
        "Humidity": weather["humidity"] / 100,
        "Wind Speed (km/h)": weather["wind_speed"] * 3.6,
        "Wind Bearing (degrees)": 180,
        "Pressure (millibars)": weather["pressure"],
        "Visibility (km)": 10,
        "Summary": summary,
        "Precip Type": precip,
        "Month": 8,
        "Day": 5,
        "Hour": 12,
        "Temp_1hr_Ago": weather["temperature"],
        "Temp_2hr_Ago": weather["temperature"],
        "Temp_3hr_Ago": weather["temperature"],
        "Humidity_1hr_Ago": weather["humidity"] / 100,
        "Pressure_1hr_Ago": weather["pressure"],
        "Wind_1hr_Ago": weather["wind_speed"] * 3.6
    }])

    prediction = model.predict(data)[0]

    return render_template(
        "index.html",
        city=city.title(),
        current_temp=round(weather["temperature"], 1),
        predicted_temp=round(prediction, 1),
        condition=weather["condition"]
    )


if __name__ == "__main__":
    app.run(debug=True)