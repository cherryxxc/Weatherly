import sqlite3
from pathlib import Path

database_folder = Path.home() / "AppData" / "Roaming" / "Weatherly"
database_folder.mkdir(parents=True, exist_ok=True)

database_file = database_folder / "weatherly.db"


def create_table(db_path=database_file):

    # Creates the favourites table in the SQLite database
    # if it does not already exist.

    connection = sqlite3.connect(db_path)

    cur = connection.cursor()
    cur.execute('CREATE TABLE IF NOT EXISTS favourites('

            'id INTEGER PRIMARY KEY, '
            'city TEXT,'
            'country TEXT,'
            'latitude FLOAT,'
            'longitude FLOAT)')

    connection.commit()
    connection.close()

def add_favourite(city, country, latitude, longitude, db_path=database_file):

    # Saves a city's name, country and geographical coordinates
    # in the favourites database.

    connection = sqlite3.connect(db_path)

    cur = connection.cursor()

    cur.execute("INSERT INTO favourites (city, country, latitude, longitude) "
                "VALUES (?, ?, ?, ?)", (city, country, latitude, longitude))

    connection.commit()
    connection.close()

def get_favourites(db_path=database_file):

    # Retrieves all saved favourite cities from the database
    # and returns them as a list of records.

    connection = sqlite3.connect(db_path)
    cur = connection.cursor()
    cur.execute("SELECT * FROM favourites")
    favourites = cur.fetchall()
    connection.close()
    return favourites

def remove_favourite(favourite_id, db_path=database_file):

    # Deletes a favourite city from the database
    # using its unique ID.

    connection = sqlite3.connect(db_path)
    cur = connection.cursor()
    cur.execute("DELETE FROM favourites WHERE id = ?", (favourite_id,))
    connection.commit()
    connection.close()

