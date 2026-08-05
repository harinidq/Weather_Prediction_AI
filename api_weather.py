import requests

API_KEY = "17adb225023fdcd08b6a1319453959c0"


def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    weather = {
        "temperature": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "wind_speed": data["wind"]["speed"],
        "condition": data["weather"][0]["main"]
    }

    return weather


# Test
if __name__ == "__main__":

    city = input("Enter City: ")

    weather = get_weather(city)

    if weather:
        print(weather)
    else:
        print("City not found!")