
import datetime

import customtkinter as ctk
from PIL import Image

from api.weather_api import find_city, get_weather, weather_codes
from database.database import (
    add_favourite,
    get_favourites,
    remove_favourite,
)
from pathlib import Path

import sys

class MainWindow(ctk.CTk):

    def __init__(self):

        # Initialises the main application window and its GUI components.


        super().__init__()

        self.title("Weatherly")
        self.geometry("1400x900")
        self.configure(fg_color="#cecece")

        self.main_frame = ctk.CTkFrame(self,
                                       fg_color="#002747",)

        self.main_frame.pack(fill="both", expand=True)
        self.top_frame = ctk.CTkFrame(self.main_frame,
                                      fg_color="#002747",
                                      height=70)
        self.top_frame.pack(fill="x")

        self.content_frame = ctk.CTkFrame(self.main_frame,
                                          fg_color="transparent",
                                          )
        self.content_frame.pack(fill="both", expand=True)
        self.content_frame.grid_columnconfigure(0, weight= 0, minsize=570)
        self.content_frame.grid_columnconfigure(1, weight= 0, minsize=820)

        self.current_weather_frame = ctk.CTkFrame(self.content_frame,
                                                  fg_color="#216EAD",
                                                  height=490,
                                                  width=570
                                                  )
        self.current_weather_frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        self.current_weather_frame.grid_propagate(False)

        self.weather_details_frame = ctk.CTkFrame(self.current_weather_frame,
                                                  fg_color="transparent",)

        self.weather_details_frame.grid_columnconfigure(0, minsize=150)
        self.weather_details_frame.grid_columnconfigure(1, minsize=150)
        self.weather_details_frame.grid_columnconfigure(2, minsize=150)


        self.weather_details_card1 = ctk.CTkFrame(self.weather_details_frame,
                                                  fg_color="#002747",
                                                  width=150,
                                                  height=110)

        self.weather_details_card1.grid(row=0, column=0, sticky="nsew", padx=5)
        self.weather_details_card1.grid_propagate(False)
        self.detail_card_label1 = ctk.CTkLabel(self.weather_details_card1,
                                               text="Feels like",
                                               font=("Arial", 16, "bold"),
                                               text_color="white", )
        self.detail_card_label1.pack(pady=(12,0))

        self.weather_details_card2 = ctk.CTkFrame(self.weather_details_frame,
                                                  fg_color="#002747",
                                                  width=150,
                                                  height=110)

        self.weather_details_card2.grid(row=0, column=1, sticky="nsew", padx=5)
        self.weather_details_card2.grid_propagate(False)

        self.detail_card_label2 = ctk.CTkLabel(self.weather_details_card2,
                                               text="Humidity",
                                               font=("Arial", 16, "bold"),
                                               text_color="white", )
        self.detail_card_label2.pack(pady=(12, 0))

        self.weather_details_card3 = ctk.CTkFrame(self.weather_details_frame,
                                                  fg_color="#002747",
                                                  width=150,
                                                  height=110)

        self.weather_details_card3.grid(row=0, column=2, sticky="nsew", padx=5)
        self.weather_details_card3.grid_propagate(False)

        self.detail_card_label3 = ctk.CTkLabel(self.weather_details_card3,
                                               text="Wind",
                                               font=("Arial", 16, "bold"),
                                               text_color="white",)

        self.detail_card_label3.pack(pady=(12, 0))

        self.favorites_frame = ctk.CTkFrame(self,
                                            fg_color="#002747")



        self.favorites_heading = ctk.CTkLabel(self.favorites_frame,
                                              text="Favorite Cities",
                                              font=("Arial", 28, "bold"),)
        self.favorites_heading.pack(pady=20)

        self.home_button = ctk.CTkButton(self.favorites_frame,
                                              text="Home",
                                              command=self.show_home)
        self.home_button.pack(anchor="nw", padx=20, pady=10)

        self.favorites_button = ctk.CTkButton(self.top_frame,
                                              text="Favorites",
                                              text_color="white",
                                              command=self.show_favorites)
        self.favorites_button.pack(side="right", padx=(0,20), pady=(10,10))

        self.favourite_cities_frame = ctk.CTkScrollableFrame(self.favorites_frame,
                                                             fg_color="transparent")

        self.favourite_cities_frame.pack(fill="both", expand=True, pady=20)
        self.main_heading = ctk.CTkLabel(
            self.top_frame,
            text="Weatherly",
            font=("Arial", 28, "bold"),
            text_color="white",

        )
        self.main_heading.pack(side="left",padx=20,pady=(10,10))

        self.city_input = ctk.CTkEntry(
            self.top_frame,
            placeholder_text="Enter city name...",
            width=350,
            height=45,

        )

        self.city_input.pack(side="left", padx=10, pady=10)

        self.search_button = ctk.CTkButton(
            self.top_frame,
            text="⌕",
            width=40,
            height=40,
            command=self.search_city
        )

        self.search_button.pack(side="left", padx=10, pady=10)

        self.status_label = ctk.CTkLabel(self.top_frame,
            text="",
            text_color="red",
            width=350,
            height=40)

        self.status_label.pack(side="left", padx=10, pady=10)
        self.right_now_label = ctk.CTkLabel(self.current_weather_frame,
                                            text="Right Now",
                                            text_color="white",
                                            font=("Arial",20,"bold"))
        self.right_now_label.pack(pady=(10, 5))
        self.city_frame = ctk.CTkFrame(self.current_weather_frame,
                                       fg_color="transparent")
        self.city_frame.pack(pady=(10,5))

        self.city_label = ctk.CTkLabel(self.city_frame,
                                       text="",
                                       font=("Arial",24,"bold"),
                                       text_color="white",
                                       )
        self.city_label.pack(side="left",pady=(10, 5))

        self.favourite_button = ctk.CTkButton(self.city_frame,
                                              text="",
                                              fg_color="transparent",
                                              text_color="white",
                                              font=("Arial",28,"bold"),
                                              command = self.save_favourite,
                                              width=40,
                                              height=40)
        self.favourite_button.pack(side="right", pady=(10, 5))

        self.current_temperature_frame = ctk.CTkFrame(self.current_weather_frame,
                                                      fg_color="transparent",)
        self.current_temperature_frame.pack(pady=(10, 0), anchor="center")

        self.current_weather_icon_label = ctk.CTkLabel(self.current_temperature_frame,
                                                       text="")

        self.current_weather_icon_label.pack(padx=10, pady=(0, 10))

        self.temperature_label = ctk.CTkLabel(self.current_temperature_frame,
          text="",
          text_color="white",
          font=("Arial",48,"bold"),)

        self.temperature_label.pack(pady=(10, 0))



        self.weather_description_label = ctk.CTkLabel(self.current_weather_frame,
                                                      text="",
                                                      text_color="white",
                                                      font=("Arial",18,"bold"),)

        self.weather_description_label.pack(pady=(10,0))

        if hasattr(sys, "_MEIPASS"):
            icon_folder = Path(sys._MEIPASS)
        else:
            icon_folder = Path(__file__).parent.parent




        self.sunny_image= ctk.CTkImage(
            light_image=Image.open(icon_folder / "assets" / "weather" / "Sunny.png"),
            size=(64,64)
        )

        self.partly_cloudy_image = ctk.CTkImage(
            light_image=Image.open(icon_folder / "assets" / "weather" / "PartlyCloudy.png"),
            size=(64, 64)
        )

        self.rain_thunder_image = ctk.CTkImage(
            light_image=Image.open(icon_folder / "assets" / "weather" / "RainThunder.png"),
            size=(64, 64)
        )

        self.rainy_image = ctk.CTkImage(
            light_image=Image.open(icon_folder / "assets" / "weather" / "Rainy.png"),
            size=(64, 64)
        )

        self.snowy_image = ctk.CTkImage(
            light_image=Image.open(icon_folder / "assets" / "weather" / "Snowy.png"),
            size=(64, 64)
        )

        self.humidity_label = ctk.CTkLabel(self.weather_details_card2,
          text="",
          text_color="white",
          font=("Arial",18,"bold"))

        self.humidity_label.pack(pady=(10, 0))

        self.feels_like_label = ctk.CTkLabel(self.weather_details_card1,
          text="",
          text_color="white",
          font = ("Arial", 18, "bold"))
        self.feels_like_label.pack(pady=(10, 0))

        self.wind_speed_label = ctk.CTkLabel(self.weather_details_card3,
          text="",
          text_color="white",
          font = ("Arial", 18, "bold"))
        self.wind_speed_label.pack(pady=(10, 0))

        self.weather_details_frame.pack(pady=(10, 0))


        self.hourly_frame = ctk.CTkFrame(self.content_frame,
          width=820,
          height=350,
          fg_color="#1E6BA8")
        self.hourly_frame.grid(row=0, column=1, padx=5, pady=5)
        self.hourly_frame.grid_propagate(False)

        self.heading = ctk.CTkLabel(self.hourly_frame,
                                    text="Hourly Forecast",
                                    font=("Arial", 28, "bold"),
                                    width=300,
                                    text_color="white")
        self.heading.pack(anchor="nw", padx=15, pady=(5, 5))

        self.cards_container = ctk.CTkScrollableFrame(self.hourly_frame,
                                                      width=780,
                                                      height=350,
                                                      orientation="horizontal",
                                                      )
        self.cards_container.pack(padx=15, pady=2)

        self.daily_frame = ctk.CTkFrame(self.content_frame,
                                         width=1300,
                                         height=350,
                                         fg_color="#1E6BA8")
        self.daily_frame.grid(row=1,column=0, columnspan=2, sticky="nsew", padx=5, pady=5)
        self.daily_frame.grid_propagate(False)

        self.daily_heading = ctk.CTkLabel(self.daily_frame,
                                    text="7-Day Forecast",
                                    font=("Arial", 28, "bold"),
                                    width=300,
                                    text_color="white")
        self.daily_heading.pack(anchor="nw", padx=15, pady=(5, 5))

        self.daily_cards_container = ctk.CTkScrollableFrame(self.daily_frame,
                                                      width=1300,
                                                      height=300,
                                                      orientation="horizontal",
                                                      )
        self.daily_cards_container.pack(padx=15, pady=5)





    def search_city(self):
        # Searches for a city entered by the user. Validates the input, retrieves the city's location
        # and displays its current weather and forecasts.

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
                        self.favourite_button.configure(text="♡", text_color="white")
                else:
                    self.favourite_button.configure(text="♥", text_color="white")



                self.current_location = location
                self.status_label.configure(text="City found!", text_color="green")
                self.city_label.configure(text=f"{location['city']}, {location['country']}", text_color="white")
                weather = get_weather(location["latitude"], location["longitude"])

                self.display_weather(weather)

                return weather

            else:
                self.status_label.configure(text="City not found", text_color="red")
                return None

    def save_favourite(self):

        # Adds the currently selected city to favourites
        # or removes it if it has already been saved.
        # Updates the favourite button and status message.


        if self.current_location is not None:
            favourites = get_favourites()
            already_saved = False
            for favourite_id, city, country, latitude, longitude in favourites:
                if city == self.current_location['city'] and country == self.current_location['country']:
                    already_saved = True
                    remove_favourite(favourite_id)
                    self.favourite_button.configure(text="♡", text_color="white")
                    self.status_label.configure(text="City removed", text_color="green")
                    break

            if not already_saved:
                add_favourite(self.current_location['city'], self.current_location['country'],
                              self.current_location['latitude'], self.current_location['longitude'])

                self.status_label.configure(text="City saved", text_color="green")
                self.favourite_button.configure(text="♥", text_color="white")

    def show_favorites(self):

        # Switches from the main weather screen to the favourites screen
        # and loads the saved cities.

        self.main_frame.pack_forget()
        self.favorites_frame.pack(fill="both", expand=True)
        self.load_favorites()

    def load_favorites(self):

        # Retrieves saved cities from the SQLite database
        # and displays them in the favourites screen.
        # Clears existing widgets before loading the updated list.


        favorites = get_favourites()
        for widget in self.favourite_cities_frame.winfo_children():
            widget.destroy()
        if not favorites:
            no_city_label = ctk.CTkLabel(self.favourite_cities_frame,
                                         text="No favorite cities found!",
                                         font=("Arial", 28, "bold"),)
            no_city_label.pack(anchor="center",pady=5)
        for favourite_id, city, country, latitude, longitude in favorites:
            city_row = ctk.CTkFrame(self.favourite_cities_frame,
                                    fg_color="#216EAD",
                                    corner_radius=12)
            city_row.pack(fill="x",pady=10,padx=10)

            city_button = ctk.CTkButton(city_row,
                                        fg_color="transparent",
                                        text_color="white",
                                        font=("Arial", 22, "bold"),
                                        hover_color="#195487",
                                        text=f"{city}, {country}",
                                        command= lambda city=city, country=country,
                                                 latitude=latitude, longitude=longitude:
                                                    self.select_favorite(city, country, latitude, longitude))
            city_button.pack(side="left", pady=5, anchor="w")
            heart_button = ctk.CTkButton(city_row,
                                         text="♥",
                                         text_color="white",
                                         font=("Arial", 26, "bold"),
                                         fg_color="transparent",
                                         width=45,
                                         height=40,
                                         hover_color="#195487",
                                         command= lambda favourite_id=favourite_id: self.delete_favourite(favourite_id))
            heart_button.pack(side="right", pady=5, padx=12)

    def delete_favourite(self, favourite_id):

        # Removes a selected city from the favourites database.
        # Updates the favourite button if the deleted city
        # is currently displayed and refreshes the favourites list.

        favourites = get_favourites()

        for fav_id, city, country, latitude, longitude in favourites:
            if fav_id == favourite_id:

                if (self.current_location is not None
                        and self.current_location["city"] == city
                        and self.current_location["country"] == country):
                    self.favourite_button.configure(
                        text="♡",
                        text_color="white"
                    )

                break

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
            self.favourite_button.configure(text="♡", text_color="white")
        else:
            self.favourite_button.configure(text="♥", text_color="white")

    def show_home(self):

        # Returns the user from the favourites screen
        # to the main weather screen.

        self.favorites_frame.pack_forget()
        self.main_frame.pack(fill="both", expand=True)

    def weather_icon(self, code):

        # Returns the appropriate weather icon based on
        # the weather code received from the Open-Meteo API.

        if code == 0 or code == 1:
            return self.sunny_image
        elif code == 2 or code == 3 or code == 45 or code == 48:
            return self.partly_cloudy_image
        elif code in range(51,68) or code in range(80,83):
            return self.rainy_image
        elif code in range(95,100):
            return self.rain_thunder_image
        elif code in range(71,79) or code in range(85,87):
            return self.snowy_image
        else:
            return None

    def display_weather(self, weather):

        # Updates the interface with current weather conditions,
        # hourly forecasts and the seven-day weather forecast.
        # Displays weather icons and relevant weather information.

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
                                     height=320,
                                     fg_color="#0c4572")
            hour_card.pack(side="left", padx=15)
            hour_card.pack_propagate(False)

            time_label = ctk.CTkLabel(hour_card,
                                      text=time[-5:],
                                      font=("Arial", 28, "bold"))
            time_label.pack(pady=10)


            weather_icon_label = ctk.CTkLabel(hour_card,
                                              image=self.weather_icon(code),
                                              text="")
            weather_icon_label.pack(pady=5)

            temperature_label = ctk.CTkLabel(hour_card,
                                             text=f"{temperature}°C",
                                             text_color="white",
                                             font=("Arial", 20, "bold"))
            temperature_label.pack(pady=5)

            code_label = ctk.CTkLabel(hour_card,
                                      text=f"{weather_codes[code]}",
                                      text_color="white",
                                      font=("Arial", 16, "bold"))
            code_label.pack(pady=5)

            weather_details_frame = ctk.CTkFrame(
                hour_card,
                fg_color="transparent"
            )
            weather_details_frame.pack(fill="x", padx=10, pady=10)
            weather_details_frame.grid_columnconfigure(0, weight=1)
            weather_details_frame.grid_columnconfigure(1, weight=1)






            text_feels_like_label = ctk.CTkLabel(weather_details_frame,
                                            text="Feels like ",
                                            text_color="white",
                                            font=("Arial", 18, "bold"))
            text_feels_like_label.grid(column=0, row=0, sticky="w")

            text_humidity_label = ctk.CTkLabel(weather_details_frame,
                                          text="Humidity ",
                                          text_color="white",
                                          font=("Arial", 18, "bold"))
            text_humidity_label.grid(column=0, row=1, sticky="w")

            text_wind_label = ctk.CTkLabel(weather_details_frame,
                                      text="Wind speed",
                                      text_color="white",
                                      font=("Arial", 18, "bold"))
            text_wind_label.grid(column=0, row=2, sticky="w")

            feels_like_label = ctk.CTkLabel(weather_details_frame,
                                            text=f"{feels_like}°C",
                                            text_color="white",
                                            font=("Arial", 18, "bold"))
            feels_like_label.grid(column=1,row=0, sticky="e")

            humidity_label = ctk.CTkLabel(weather_details_frame,
                                          text=f"{humidity}%",
                                          text_color="white",
                                          font=("Arial", 18, "bold"))
            humidity_label.grid(column=1,row=1, sticky="e")


            wind_label = ctk.CTkLabel(weather_details_frame,
                                      text=f"{wind}km/h",
                                      text_color="white",
                                      font=("Arial", 18, "bold"))
            wind_label.grid(column=1,row=2, sticky="e")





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

            weather_icon_label = ctk.CTkLabel(daily_card,
                                              image=self.weather_icon(daily_code),
                                              text="")
            weather_icon_label.pack(pady=5)

            max_temperature_label = ctk.CTkLabel(daily_card,
                                                 text=f"{temperature_max}°C",
                                                 font=("Arial", 28, "bold"))
            max_temperature_label.pack(pady=10)

            min_temperature_label = ctk.CTkLabel(daily_card,
                                                 text=f"{temperature_min}°C",
                                                 font=("Arial", 20, "bold"),
                                                 text_color="grey")

            min_temperature_label.pack(pady=10)

            code_label = ctk.CTkLabel(daily_card,
                                      text=f"{weather_codes[daily_code]}",
                                      text_color="white",
                                      font=("Arial", 16, "bold"))
            code_label.pack(pady=10)




        self.current_weather_icon_label.configure(image=self.weather_icon(weather["current_weather_code"]))
        self.temperature_label.configure(text=f"{weather['temperature']}°C", text_color="white")
        self.weather_description_label.configure(text=f"{weather['current_weather_description']}", text_color="white")
        self.humidity_label.configure(text=f"{weather['humidity']}%", text_color="white")
        self.feels_like_label.configure(text=f"{weather['feels_like']}°C", text_color="white")
        self.wind_speed_label.configure(text=f"{weather['wind_speed']}km/h", text_color="white")
