import sqlite3

connection = sqlite3.connect("student_db.db")

cursor = connection.cursor()

cursor.execute("""INSERT INTO student (name, age, course) VALUES (?, ?, ?) """ ,("Nikhil", 29, "Python"))

connection.commit()

print("data inserted successfully")

connection.close()
