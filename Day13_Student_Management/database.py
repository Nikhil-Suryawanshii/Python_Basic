import sqlite3

def get_connection():
  connection = sqlite3.connect("student_management.db")
  print("connected to the database successfully")
  return connection