import requests
import pandas as pd
import os

# Replace with your API key
API_KEY = "17adb225023fdcd08b6a1319453959c0"

CITY = "Chennai"

url = (
    f"https://api.openweathermap.org/data/2.5/weather"
    f"?q={CITY}&appid={API_KEY}&units=metric"
)

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    weather = {
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind_speed": data["wind"]["speed"]
    }

    df = pd.DataFrame([weather])

    os.makedirs("dataset", exist_ok=True)

    df.to_csv("dataset/weather_data.csv", index=False)

    print("Weather data saved successfully!")
    print(df)

else:
    print("Error:", response.status_code)
    print(response.text)