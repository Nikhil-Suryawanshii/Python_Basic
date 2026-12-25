from database import get_connection

connection = get_connection()

cursor = connection.cursor()

cursor.execute(""" CREATE TABLE IF NOT EXISTS student   (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name STRING,
    email STRING,
    Age INTEGER,
    course STRING
) """)

connection.commit()

print("table created successfully")

connection.close()