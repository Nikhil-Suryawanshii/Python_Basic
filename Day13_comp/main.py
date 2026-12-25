import sqlite3
connection = sqlite3.connect("student_db.db")

cursor = connection.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS student (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT not null,
    age INTEGER,
    course TEXT
)""")

connection.commit()

print("student table created successfully")

connection.close()
print("connection close")
