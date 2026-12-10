import sqlite3
from pathlib import Path

database_folder = Path(__file__).parent
database_file = database_folder / 'weatherly.db'


def create_table():
    connection = sqlite3.connect(database_file)

    cur = connection.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS favourites('

            'id INTEGER PRIMARY KEY, '
            'city TEXT,'
            'country TEXT,'
            'latitude FLOAT,'
            'longitude FLOAT)')

    connection.commit()
    connection.close()

def add_favourite(city, country, latitude, longitude):
    connection = sqlite3.connect(database_file)

    cur = connection.cursor()

    cur.execute("INSERT INTO favourites (city, country, latitude, longitude) "
                "VALUES (?, ?, ?, ?)", (city, country, latitude, longitude))

    connection.commit()
    connection.close()

def get_favourites():
    connection = sqlite3.connect(database_file)
    cur = connection.cursor()
    cur.execute("SELECT * FROM favourites")
    favourites = cur.fetchall()
    connection.close()
    return favourites

def remove_favourite(favourite_id):
    connection = sqlite3.connect(database_file)
    cur = connection.cursor()
    cur.execute("DELETE FROM favourites WHERE id = ?", (favourite_id,))
    connection.commit()
    connection.close()

