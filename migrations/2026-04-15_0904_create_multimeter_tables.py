import sqlite3
import sys


DB_FILE = "test.db"


def up():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()

    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS multimeters (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL
    )
    """
    )

    cursor.execute(
        """
    CREATE TABLE IF NOT EXISTS sensor_data (
        id INTEGER PRIMARY KEY,
        timestamp INTEGER NOT NULL,
        value REAL NOT NULL,
        multimeter_id INTEGER NOT NULL,
        FOREIGN KEY (multimeter_id) REFERENCES multimeters (id)
    )
    """
    )

    conn.commit()
    conn.close()


def down():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute(
        """
        DROP TABLE IF EXISTS sensor_data
    """
    )
    cursor.execute(
        """
        DROP TABLE IF EXISTS multimeters
    """
    )

    conn.commit()
    conn.close()


for arg in sys.argv[1:]:
    if arg == "up":
        up()
    elif arg == "down":
        down()
