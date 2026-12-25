import sqlite3

connection = sqlite3.connect("student_db.db")

cursor = connection.cursor()

cursor.execute("""SELECT * FROM student """)

student = cursor.fetchall()

for stud in student:
    print(stud)

print("data retrived successfully")

connection.close()
