import sqlite3

connection = sqlite3.connect("prodotti.db")

with open("prodotti.sql") as f:
    connection.executescript(f.read())
connection.commit()
connection.close()
