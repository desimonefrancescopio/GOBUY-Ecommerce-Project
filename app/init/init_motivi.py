import sqlite3

connection = sqlite3.connect("motivi.db")

with open("motivi.sql") as f:
    connection.executescript(f.read())
connection.commit()
connection.close()
