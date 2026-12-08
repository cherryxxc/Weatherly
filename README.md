# Weatherly

Weatherly is a desktop weather application built with Python.

## Project version: v0.4

## Features

- Search for cities by name
- Display current weather conditions
  - temperature
  - humidity
  - apparent temperature
  - wind speed

- Display a 24-hour hourly weather forecast:
  - Hourly temperature
  - Feels-like temperature
  - Humidity
  - Wind speed
  - Weather codes
- Horizontally scrollable hourly forecast cards
- Automatically update weather information when searching for another city

- Display a 7-day daily weather forecast:
  - Daily maximum and minimum temperatures
  - Weekday and date formatting

## Technologies

- Python
- CustomTkinter - graphical user interface
- Open-Meteo API - city search and weather data
- Requests - HTTP requests

## Installation

1. Clone the repository:
   git clone https://github.com/cherryxxc/Weatherly.git

2. Install dependencies:
   `pip install -r requirements.txt`

3. Run the application:
   `python main.py`