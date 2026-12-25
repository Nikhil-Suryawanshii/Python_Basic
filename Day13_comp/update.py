import sqlite3

connection = sqlite3.connect("student_db.db")

cursor = connection.cursor()

cursor.execute(""" UPDATE student SET name=?, age=?, course=? WHERE id = ? """ ,("Chitra", 31, "Php",1))

connection.commit()

print("data updated successfully")

connection.close()
