import sqlite3

connection = sqlite3.connect("stati.db")

with open("stati.sql") as f:
    connection.executescript(f.read())
connection.commit()
connection.close()
