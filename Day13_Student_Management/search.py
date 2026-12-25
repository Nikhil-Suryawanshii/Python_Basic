from database import get_connection

connection = get_connection()

cursor = connection.cursor()

id = input("Enter the ID of the student to search: ")

cursor.execute("SELECT * FROM student WHERE id = ?", (id,))

student_data = cursor.fetchall()

for students in student_data:
   print(students)
   print("Data search successfully")

connection.close()
