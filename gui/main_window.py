from tkinter import font

import customtkinter as ctk
from api.weather_api import find_city, get_weather
import datetime
from database.database import add_favourite, get_favourites, remove_favourite, create_table
class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Weatherly")
        self.geometry("900x600")
        self.configure(fg_color="#cecece")

        self.main_frame = ctk.CTkFrame(self,
                                       fg_color="transparent",)

        self.main_frame.pack(fill="both", expand=True)

        self.favorites_frame = ctk.CTkFrame(self)

        self.favorites_heading = ctk.CTkLabel(self.favorites_frame,
                                              text="Favorite Cities",
                                              font=("Arial", 28, "bold"),)
        self.favorites_heading.pack(pady=20)

        self.home_button = ctk.CTkButton(self.favorites_frame,
                                              text="Home",
                                              command=self.show_home)
        self.home_button.pack(anchor="nw", padx=20, pady=10)

        self.favorites_button = ctk.CTkButton(self.main_frame,
                                              text="Favorites",
                                              command=self.show_favorites)
        self.favorites_button.pack(anchor="ne", padx=20, pady=10)

        self.favourite_cities_frame = ctk.CTkScrollableFrame(self.favorites_frame,)

        self.favourite_cities_frame.pack(fill="both", expand=True, pady=20)
        self.main_heading = ctk.CTkLabel(
            self.main_frame,
            text="Weatherly",
            font=("Arial", 28, "bold"),
            text_color="#202A35",

        )
        self.main_heading.pack(pady=(30,20))

        self.city_input = ctk.CTkEntry(
            self.main_frame,
            placeholder_text="Enter city name...",
            width=350,
            height=45,

        )

        self.city_input.pack(pady=(40, 20))

        self.search_button = ctk.CTkButton(
            self.main_frame,
            text="Search",
            width=350,
            height=40,
            command=self.search_city
        )

        self.search_button.pack(pady=20)

        self.status_label = ctk.CTkLabel(self.main_frame,
            text="",
            text_color="red",
            width=350,
            height=40)

        self.status_label.pack(pady=(10, 5))
        self.city_frame = ctk.CTkFrame(self.main_frame,
                                       fg_color="transparent")
        self.city_frame.pack(pady=(10,5))

        self.city_label = ctk.CTkLabel(self.city_frame,
                                       text="",
                                       font=("Arial",20,"bold"),
                                       text_color="black",
                                       )
        self.city_label.pack(side="left",pady=(10, 5))

        self.favourite_button = ctk.CTkButton(self.city_frame,
                                              text="",
                                              fg_color="transparent",
                                              text_color="black",
                                              font=("Arial",28,"bold"),
                                              command = self.save_favourite,
                                              width=40,
                                              height=40)
        self.favourite_button.pack(side="right", pady=(10, 5))

        self.temperature_label = ctk.CTkLabel(self.main_frame,
          text="Temperature: --",
          text_color="#202A35",)

        self.temperature_label.pack(pady=(10, 0))

        self.humidity_label = ctk.CTkLabel(self.main_frame,
          text="Humidity: --",
          text_color="#202A35",)

        self.humidity_label.pack(pady=(10, 0))

        self.feels_like_label = ctk.CTkLabel(self.main_frame,
          text="Feels like: --",
          text_color="#202A35",)

        self.feels_like_label.pack(pady=(10, 0))

        self.wind_speed_label = ctk.CTkLabel(self.main_frame,
          text="Wind speed: --",
          text_color="#202A35",)

        self.wind_speed_label.pack(pady=(10, 0))

        self.hourly_frame = ctk.CTkFrame(self.main_frame,
          width=820,
          height=350,
          fg_color="#1E6BA8")
        self.hourly_frame.pack(pady=20)
        self.hourly_frame.pack_propagate(False)

        self.heading = ctk.CTkLabel(self.hourly_frame,
                                    text="Hourly Forecast",
                                    font=("Arial", 28, "bold"),
                                    width=300,
                                    text_color="white")
        self.heading.pack(anchor="nw", padx=15, pady=(5, 5))

        self.cards_container = ctk.CTkScrollableFrame(self.hourly_frame,
                                                      width=780,
                                                      height=300,
                                                      orientation="horizontal",
                                                      )
        self.cards_container.pack(padx=15, pady=5)

        self.daily_frame = ctk.CTkFrame(self.main_frame,
                                         width=820,
                                         height=350,
                                         fg_color="#1E6BA8")
        self.daily_frame.pack(pady=20)
        self.daily_frame.pack_propagate(False)

        self.daily_heading = ctk.CTkLabel(self.daily_frame,
                                    text="7-Day Forecast",
                                    font=("Arial", 28, "bold"),
                                    width=300,
                                    text_color="white")
        self.daily_heading.pack(anchor="nw", padx=15, pady=(5, 5))

        self.daily_cards_container = ctk.CTkScrollableFrame(self.daily_frame,
                                                      width=780,
                                                      height=300,
                                                      orientation="horizontal",
                                                      )
        self.daily_cards_container.pack(padx=15, pady=5)





    def search_city(self):
        self.current_location = None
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
                favourites = get_favourites()
                is_in_favourites = False
                for favourite_id, city, country, latitude, longitude in favourites:

                    if city == location['city'] and country == location['country']:
                        is_in_favourites = True

                if not is_in_favourites:
                        self.favourite_button.configure(text="♡")
                else:
                    self.favourite_button.configure(text="♥")



                self.current_location = location
                self.status_label.configure(text="City found!", text_color="green")
                self.city_label.configure(text=f"{location['city']}", text_color="#202A35")
                weather = get_weather(location["latitude"], location["longitude"])

                self.display_weather(weather)

                return weather

            else:
                self.status_label.configure(text="City not found", text_color="red")
                return None

    def save_favourite(self):
        if self.current_location is not None:
            favourites = get_favourites()
            already_saved = False
            for favourite_id, city, country, latitude, longitude in favourites:
                if city == self.current_location['city'] and country == self.current_location['country']:
                    already_saved = True
                    remove_favourite(favourite_id)
                    self.favourite_button.configure(text="♡")
                    self.status_label.configure(text="City removed", text_color="green")
                    break

            if not already_saved:
                add_favourite(self.current_location['city'], self.current_location['country'],
                              self.current_location['latitude'], self.current_location['longitude'])

                self.status_label.configure(text="City saved", text_color="green")
                self.favourite_button.configure(text="♥")

    def show_favorites(self):
        self.main_frame.pack_forget()
        self.favorites_frame.pack(fill="both", expand=True)
        self.load_favorites()
    def load_favorites(self):
        favorites = get_favourites()
        for widget in self.favourite_cities_frame.winfo_children():
            widget.destroy()
        if not favorites:
            no_city_label = ctk.CTkLabel(self.favourite_cities_frame,
                                         text="No favorite cities found!",
                                         font=("Arial", 28, "bold"),)
            no_city_label.pack(anchor="center",pady=5)
        for favourite_id, city, country, latitude, longitude in favorites:
            city_row = ctk.CTkFrame(self.favourite_cities_frame,)
            city_row.pack(fill="x",pady=5)

            city_button = ctk.CTkButton(city_row,
                                        text=f"{city}, {country}",
                                        command= lambda city=city, country=country,
                                                 latitude=latitude, longitude=longitude:
                                                    self.select_favorite(city, country, latitude, longitude))
            city_button.pack(side="left", pady=5)
            heart_button = ctk.CTkButton(city_row,
                                         text="♥",
                                         command= lambda favourite_id=favourite_id: self.delete_favourite(favourite_id))
            heart_button.pack(side="right", pady=5)
    def delete_favourite(self, favourite_id):
        remove_favourite(favourite_id)
        self.load_favorites()
    def select_favorite(self,city, country, latitude, longitude):
        self.show_home()
        self.city_label.configure(text=f"{city}, {country}")
        weather = get_weather(latitude, longitude)

        self.display_weather(weather)
        self.current_location= {
            "city": city,
            "country": country,
            "latitude": latitude,
            "longitude": longitude
        }
        favourites = get_favourites()
        is_in_favourites = False
        for fav_id, fav_city, fav_country, fav_latitude, fav_longitude in favourites:

            if fav_city == city and fav_country == country:
                is_in_favourites = True
                break

        if not is_in_favourites:
            self.favourite_button.configure(text="♡")
        else:
            self.favourite_button.configure(text="♥")

    def show_home(self):
        self.favorites_frame.pack_forget()
        self.main_frame.pack(fill="both", expand=True)

    def display_weather(self, weather):
        for widget in self.cards_container.winfo_children():
            widget.destroy()

        for time, temperature, feels_like, humidity, wind, code in zip(weather["time"],
                                                                       weather["hourly_temperature"],
                                                                       weather["hourly_feels_like"],
                                                                       weather["hourly_humidity"],
                                                                       weather["hourly_wind_speed"],
                                                                       weather["hourly_weather_code"]):
            hour_card = ctk.CTkFrame(self.cards_container,
                                     width=300,
                                     height=260,
                                     fg_color="#0c4572")
            hour_card.pack(side="left", padx=15)
            hour_card.pack_propagate(False)

            time_label = ctk.CTkLabel(hour_card,
                                      text=time[-5:],
                                      font=("Arial", 28, "bold"))
            time_label.pack(pady=10)

            temperature_label = ctk.CTkLabel(hour_card,
                                             text=f"{temperature}°C",
                                             font=("Arial", 28, "bold"))
            temperature_label.pack(pady=10)

            feels_like_label = ctk.CTkLabel(hour_card,
                                            text=f"Feels like {feels_like}°C",
                                            font=("Arial", 20, "bold"))
            feels_like_label.pack(pady=10)

            humidity_label = ctk.CTkLabel(hour_card,
                                          text=f"Humidity {humidity}%",
                                          font=("Arial", 20, "bold"))
            humidity_label.pack(pady=10)

            wind_label = ctk.CTkLabel(hour_card,
                                      text=f"Wind speed {wind}km/h",
                                      font=("Arial", 20, "bold"))
            wind_label.pack(pady=10)

        for widget in self.daily_cards_container.winfo_children():
            widget.destroy()

        for daily_time, temperature_max, temperature_min, daily_code in zip(weather["daily_time"],
                                                                            weather["daily_temperature_max"],
                                                                            weather["daily_temperature_min"],
                                                                            weather["daily_weather_code"]):
            daily_card = ctk.CTkFrame(self.daily_cards_container,
                                      width=300,
                                      height=260,
                                      fg_color="#0c4572")
            daily_card.pack(side="left", padx=15)
            daily_card.pack_propagate(False)

            daily_time_converted = datetime.datetime.strptime(daily_time, "%Y-%m-%d")

            daily_time_label = ctk.CTkLabel(daily_card,
                                            text=daily_time_converted.strftime("%A, %d %b"),
                                            font=("Arial", 28, "bold"))
            daily_time_label.pack(pady=10)

            max_temperature_label = ctk.CTkLabel(daily_card,
                                                 text=f"{temperature_max}°C",
                                                 font=("Arial", 28, "bold"))
            max_temperature_label.pack(pady=10)

            min_temperature_label = ctk.CTkLabel(daily_card,
                                                 text=f"{temperature_min}°C",
                                                 font=("Arial", 20, "bold"),
                                                 text_color="grey")

            min_temperature_label.pack(pady=10)

        self.temperature_label.configure(text=f"Temperature: {weather['temperature']}°C", text_color="#202A35")
        self.humidity_label.configure(text=f"Humidity: {weather['humidity']}%", text_color="#202A35")
        self.feels_like_label.configure(text=f"Feels like: {weather['feels_like']}°C", text_color="#202A35")
        self.wind_speed_label.configure(text=f"Wind speed: {weather['wind_speed']}km/h", text_color="#202A35")
