# Weatherly

Weatherly is a desktop weather application developed in Python using CustomTkinter. It allows users to search for cities, view current weather conditions, and access hourly and daily forecasts. Users can also save their favourite cities locally using an SQLite database.

## Project version: v0.6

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
  - Weather descriptions
- Horizontally scrollable hourly forecast cards.
- Automatically update weather information when searching for another city.

- Display a 7-day daily weather forecast:
  - Daily maximum and minimum temperatures.
  - Weekday and date formatting.

- Save and remove favourite cities.
- Access favourite cities through a dedicated screen.
- Load weather information for saved cities.
- Store favourite cities locally using SQLite.
- Display a message when the favourite list is empty.
- Weather icons based on weather conditions.
- Weather descriptions for current conditions and forecasts.

## Technologies

- Python
- CustomTkinter - graphical user interface
- Open-Meteo API - city search and weather data https://open-meteo.com/
- Requests - HTTP requests
- SQLite - Local database for favourite cities

## Project Structure

Weatherly/
├── api/              # API communication and weather data
├── database/         # SQLite database operations
├── gui/              # Graphical user interface
├── services/         # Application services
├── tests/            # Application tests
├── main.py           # Application entry point
├── requirements.txt  # Project dependencies
└── README.md         # Project documentation

## Requirements
- Python 3.x
- pip
- Internet connection

## Installation

1. Clone the repository:
   git clone https://github.com/cherryxxc/Weatherly.git


2. Navigate to the project directory:
   `cd Weatherly`


3. Install dependencies:
   `pip install -r requirements.txt`

4. Run the application:
   `python main.py`

## How to Use

1. Enter a city name in the search field.

2. Press the Search button to retrieve weather information.

3. View the current weather, hourly forecast and 7-day forecast.

4. Use the heart button to add or remove a city from favourites.

5. Open the Favorites screen to view saved cities.

6. Select a favourite city to load its weather information.

7. Use the heart button next to a city in the Favorites screen to remove it.