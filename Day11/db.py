import sqlite3

def get_connection():
    connection = sqlite3.connect("company_db")
    print("connection successfully connected")
    return connection