import sqlite3

connection = sqlite3.connect("student_db.db")

cursor = connection.cursor()

cursor.execute("""DELETE FROM student WHERE id = ?""", (2, ))

connection.commit()

print("data deleted successfully")

connection.close()
