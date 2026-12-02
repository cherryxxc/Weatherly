import requests




def find_city(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
    "name": city,
    "count":1,
    "language":"en",
    "countryCode":"GB"
    }
    response = requests.get(url, params=params)
    data = response.json()
    if len(data["results"]) > 0:
        location = data["results"][0]
        city_name = location["name"]
        country = location["country"]
        latitude = location["latitude"]
        longitude = location["longitude"]
        return {
            "city": city_name,
            "country": country,
            "latitude": latitude,
            "longitude": longitude

        }
    else:
        print("City not found")
        return None

def get_weather(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "longitude" : longitude,
        "latitude" : latitude,
        "current":[
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m"
        ]
    }
    response = requests.get(url, params=params)
    data = response.json()
    weather = {
        "temperature": data["current"]["temperature_2m"],
        "humidity": data["current"]["relative_humidity_2m"],
        "feels_like": data["current"]["apparent_temperature"],
        "wind_speed": data["current"]["wind_speed_10m"]
    }

    return weather
