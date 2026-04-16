import sqlite3

connection = sqlite3.connect("corrieri.db")

with open("corrieri.sql") as f:
    connection.executescript(f.read())
connection.commit()
connection.close()
