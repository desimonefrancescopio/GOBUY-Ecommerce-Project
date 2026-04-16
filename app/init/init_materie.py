import sqlite3

connection = sqlite3.connect("materie.db")

with open("materie.sql") as f:
    connection.executescript(f.read())
connection.commit()
connection.close()
