from database import get_connection

connection = get_connection()

cursor = connection.cursor()

student_name = input("Enter Your Name: ")
email = input("Enter Your Email:")
age = input("Enter Your Age:")
course = input("Enter Your Course:")

cursor.execute("INSERT INTO student (student_name, email, age, course) VALUES (?, ?, ?, ?)", ( student_name, email, age, course))

connection.commit()

print("data inserted successfully")

connection.close()