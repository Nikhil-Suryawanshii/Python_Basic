from db import get_connection

connection = get_connection()

cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS employee (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        salary INTEGER,
        department INTEGER
    )
""")

connection.commit()

print("Table created successfully")

connection.close()
