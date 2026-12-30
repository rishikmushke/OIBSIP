import requests

API_KEY = "YOUR_API_KEY"

def weather_app():

    print("\n===== BASIC WEATHER APP =====")

    city = input("Enter city name: ").strip()

    if city == "":
        print("City name cannot be empty.")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 200:

            data = response.json()

            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            description = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]

            print("\n===== WEATHER DETAILS =====")
            print("City:", data["name"])
            print("Temperature:", temperature, "°C")
            print("Temperature:", round((temperature * 9/5) + 32, 2), "°F")
            print("Humidity:", humidity, "%")
            print("Weather:", description.title())
            print("Wind Speed:", wind_speed, "m/s")

        else:
            print("Error:", response.json().get("message", "Unable to get weather data."))

    except requests.exceptions.Timeout:
        print("Request timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        print("Network error. Check your internet connection.")

    except requests.exceptions.RequestException:
        print("Something went wrong while fetching weather data.")


weather_app()
