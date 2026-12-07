import customtkinter as ctk
from api.weather_api import find_city, get_weather

class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Weatherly")
        self.geometry("900x600")
        self.configure(fg_color="#cecece")

        self.heading = ctk.CTkLabel(
            self,
            text="Weatherly",
            font=("Arial", 28, "bold"),
            text_color="#202A35",

        )
        self.heading.pack(pady=(30,20))

        self.city_input = ctk.CTkEntry(
            self,
            placeholder_text="Enter city name...",
            width=350,
            height=45,

        )

        self.city_input.pack(pady=(40, 20))

        self.search_button = ctk.CTkButton(
            self,
            text="Search",
            width=350,
            height=40,
            command=self.search_city
        )

        self.search_button.pack(pady=(50, 20))

        self.status_label = ctk.CTkLabel(self,
            text="",
            text_color="red",
            width=350,
            height=40)

        self.status_label.pack(pady=(30, 5))

        self.temperature_label = ctk.CTkLabel(self,
          text="Temperature: --",
          text_color="#202A35",)

        self.temperature_label.pack(pady=(30, 0))

        self.humidity_label = ctk.CTkLabel(self,
          text="Humidity: --",
          text_color="#202A35",)

        self.humidity_label.pack(pady=(10, 0))

        self.feels_like_label = ctk.CTkLabel(self,
          text="Feels like: --",
          text_color="#202A35",)

        self.feels_like_label.pack(pady=(10, 0))

        self.wind_speed_label = ctk.CTkLabel(self,
          text="Wind speed: --",
          text_color="#202A35",)

        self.wind_speed_label.pack(pady=(10, 0))


    def search_city(self):
        city = self.city_input.get().strip()
        if not city:


            self.status_label.configure(text="Please enter a city", text_color="red")
            self.city_input.delete(0, "end")
            return None
        elif city.isdigit():
            self.status_label.configure(text="City name cannot contain only numbers", text_color="red")
            self.city_input.delete(0, "end")
            return None
        else:
            self.temperature_label.configure(text=f"Temperature: --", text_color="#202A35")
            self.humidity_label.configure(text=f"Humidity: --", text_color="#202A35")
            self.feels_like_label.configure(text=f"Feels like: --", text_color="#202A35")
            self.wind_speed_label.configure(text=f"Wind speed: --", text_color="#202A35")
            self.status_label.configure(text=f"Searching for {city}... ", text_color="green")
            self.city_input.delete(0, "end")
            location = find_city(city)
            if location is not None:


                weather = get_weather(location["latitude"], location["longitude"])
                self.temperature_label.configure(text=f"Temperature: {weather['temperature']}°C", text_color="#202A35")
                self.humidity_label.configure(text=f"Humidity: {weather['humidity']}%", text_color="#202A35")
                self.feels_like_label.configure(text=f"Feels like: {weather['feels_like']}°C", text_color="#202A35")
                self.wind_speed_label.configure(text=f"Wind speed: {weather['wind_speed']}km/h", text_color="#202A35")
                return weather

            else:
                self.status_label.configure(text="City not found", text_color="red")
                return None
