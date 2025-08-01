import sqlite3
# Initialise connection to database
connection = sqlite3.connect("videogames.db")
# Create cursor for execution of queries
cursor = connection.cursor()