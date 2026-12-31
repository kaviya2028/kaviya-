
import requests

def get_weather():

    city = input("Enter city name: ")

    try:
        # Get city coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo_params = {"name": city, "count": 1}

        geo_response = requests.get(
            geo_url, params=geo_params, timeout=10
        )
        geo_data = geo_response.json()

        if "results" not in geo_data:
            print("City not found!")
            return

        latitude = geo_data["results"][0]["latitude"]
        longitude = geo_data["results"][0]["longitude"]

        # Get weather details
        weather_url = "https://api.open-meteo.com/v1/forecast"

        params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": [
                "temperature_2m",
                "relative_humidity_2m",
                "wind_speed_10m"
            ]
        }

        response = requests.get(
            weather_url, params=params, timeout=10
        )
        response.raise_for_status()

        weather = response.json()["current"]

        print("\n----- WEATHER REPORT -----")
        print("City:", city)
        print("Temperature:", weather["temperature_2m"], "°C")
        print("Humidity:", weather["relative_humidity_2m"], "%")
        print("Wind Speed:", weather["wind_speed_10m"], "km/h")
        print("--------------------------")

    except requests.exceptions.RequestException:
        print("Weather service is unavailable!")

    except (KeyError, ValueError, IndexError):
        print("Unable to get weather details!")


get_weather()
