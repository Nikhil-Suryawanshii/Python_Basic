from database import get_connection

connection = get_connection()

cursor = connection.cursor()

id = input("Enter Your Id: ")
student_name = input("Enter Your Name: ")
email = input("Enter Your Email:")
age = input("Enter Your Age:")
course = input("Enter Your Course:")

cursor.execute("UPDATE student SET student_name = ?, email = ?, age = ?, course = ? WHERE id = ?", (student_name, email, age, course, id))

connection.commit()

print("data updated successfully")

connection.close()