from api.weather_api import  find_city
from api.weather_api import get_weather

location = find_city("Birmingham")

print(get_weather(location["latitude"], location["longitude"]))



