from database.database import (
    add_favourite,
    create_table,
    get_favourites,
    remove_favourite,
)


def test_add_favourite(tmp_path):
    test_db = tmp_path / "test_weatherly.db"

    create_table(test_db)
    add_favourite("Canterbury", "UK", 51.27904, 1.07992, test_db)

    favourites = get_favourites(test_db)

    assert len(favourites) == 1
    assert favourites[0][1] == "Canterbury"
    assert favourites[0][2] == "UK"


def test_get_favourites(tmp_path):
    test_db = tmp_path / "test_weatherly.db"

    create_table(test_db)
    add_favourite("Canterbury", "UK", 51.27904, 1.07992, test_db)
    add_favourite("London", "UK", 51.5072, -0.1276, test_db)

    favourites = get_favourites(test_db)

    assert len(favourites) == 2
    assert favourites[0][1] == "Canterbury"
    assert favourites[1][1] == "London"


def test_remove_favourite(tmp_path):
    test_db = tmp_path / "test_weatherly.db"

    create_table(test_db)
    add_favourite("Canterbury", "UK", 51.27904, 1.07992, test_db)

    favourites = get_favourites(test_db)
    favourite_id = favourites[0][0]

    remove_favourite(favourite_id, test_db)

    favourites = get_favourites(test_db)

    assert len(favourites) == 0
