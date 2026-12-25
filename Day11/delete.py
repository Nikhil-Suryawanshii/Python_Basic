from db import get_connection

connection = get_connection()

cursor = connection.cursor()

id = input("Enter Your Id: ")

cursor.execute("DELETE FROM employee WHERE id = ?", (id,))

connection.commit()

print("Deleted data successfully")

connection.close()
