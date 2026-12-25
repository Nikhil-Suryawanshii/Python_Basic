from database import get_connection

connection = get_connection()

cursor = connection.cursor()

cursor.execute("SELECT * FROM student")

student_data = cursor.fetchall()

for students in student_data:
   print(students)
   print("Data view successfully")

connection.close()
