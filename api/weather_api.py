import requests


def find_city(city):

    # Searches for a city using the Open-Meteo Geocoding API.
    # Returns the city's name, country and geographical coordinates
    # if a matching location is found.

    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
    "name": city,
    "count":1,
    "language":"en",
    "countryCode":"GB"
    }
    response = requests.get(url, params=params)
    data = response.json()
    results = data.get("results", [])
    if len(results) > 0:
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
# Maps Open-Meteo weather codes to readable weather descriptions.
weather_codes = {
    0:"Clear sky",
    1:"Mainly clear",
    2:"Partly cloudy",
    3:"Overcast",
    45:"Fog",
    48:"Fog",
    51:"Drizzle",
    53:"Drizzle",
    55:"Drizzle",
    61:"Rain",
    63:"Rain",
    65:"Rain",
    71:"Snow",
    73:"Snow",
    75:"Snow",
    80:"Rain showers",
    81:"Rain showers",
    82:"Rain showers",
    95:"Thunderstorm"

}

def get_weather(latitude, longitude):

    # Retrieves current weather conditions, a 24-hour hourly forecast
    # and a seven-day forecast from the Open-Meteo API.
    # Returns the weather information as a dictionary.
    #
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "forecast_hours": 24,
        "forecast_days": 7,
        "timezone": "auto",
        "longitude" : longitude,
        "latitude" : latitude,
        "current":[
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m",
            "weather_code"
        ],
        "hourly":[
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m",
            "weather_code"
        ],
        "daily":[
            "temperature_2m_max",
            "temperature_2m_min",
            "weather_code"
        ]

    }
    response = requests.get(url, params=params)
    data = response.json()
    weather = {
        "temperature": data["current"]["temperature_2m"],
        "humidity": data["current"]["relative_humidity_2m"],
        "feels_like": data["current"]["apparent_temperature"],
        "wind_speed": data["current"]["wind_speed_10m"],
        "time": data["hourly"]["time"][0:24],
        "current_weather_code": data["current"]["weather_code"],
        "current_weather_description": weather_codes[data["current"]["weather_code"]],
        "hourly_temperature": data["hourly"]["temperature_2m"][0:24],
        "hourly_humidity": data["hourly"]["relative_humidity_2m"][0:24],
        "hourly_feels_like": data["hourly"]["apparent_temperature"][0:24],
        "hourly_wind_speed": data["hourly"]["wind_speed_10m"][0:24],
        "hourly_weather_code": data["hourly"]["weather_code"][0:24],
        "daily_temperature_max": data["daily"]["temperature_2m_max"],
        "daily_temperature_min": data["daily"]["temperature_2m_min"],
        "daily_weather_code": data["daily"]["weather_code"],
        "daily_time": data["daily"]["time"],
    }

    return weather


