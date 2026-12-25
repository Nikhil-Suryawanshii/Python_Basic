from db import get_connection

connection = get_connection()

cursor = connection.cursor()

id = input("Enter Your Id: ")
name = input("Enter your name: ")
salary = input("Enter your salary: ")
department = input("Enter your department: ")

cursor.execute(
    "UPDATE employee SET name = ?, salary = ?, department = ? WHERE id = ?",
    (name, salary, department, id),
)

connection.commit()

print("Update data successfully")

connection.close()
