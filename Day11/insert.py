from db import get_connection

connection = get_connection()

cursor = connection.cursor()

name = input("Enter your name :")
salary = input("Enter your salary :")
department = input("Enter yur department :")


cursor.execute("INSERT INTO employee (name, salary, department) VALUES (?, ?, ?)" , (name, salary, department))

connection.commit()

print("Data inserted successfully")

connection.close()
