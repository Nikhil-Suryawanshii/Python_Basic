from database import get_connection

connection = get_connection()

cursor = connection.cursor()

id = input("Enter the ID of the student to delete: ")

cursor.execute("DELETE FROM student WHERE id = ?", (id,))

connection.commit()

if cursor.rowcount > 0:
    print("Student deleted successfully!")
else:
    print("Student ID not found!")

connection.close()