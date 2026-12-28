import sqlite3


def get_connection():
    connection = sqlite3.connect("student_db.db")
    print("Database connected successfully!")
    return connection


def create_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS student (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            course TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()
    print("Table Created Successfully")


def create_student(name, age, course):
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO student (name, age, course) VALUES (?, ?, ?)",
            (name, age, course),
        )

        connection.commit()
        print("Student data inserted successfully!")

    except sqlite3.Error as e:
        print("Error: Failed to create student")
        print(f"Error: {e}")

    finally:
        if connection is not None:
            connection.close()
            print("Connection closed successfully")


def view_student():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        id = int(input("Enter Your Id: "))
        cursor.execute("SELECT * FROM student WHERE id = ?", (id,))

        student = cursor.fetchone()

        if student:
            print(f"ID: {student[0]}, Name: {student[1]}, Age: {student[2]}, Course: {student[3]}")
        else:
            print("Student not found")

    except sqlite3.Error as e:
        print("Error: Failed to view student")
        print(f"Error: {e}")

    finally:
        if connection is not None:
            connection.close()
            print("Connection closed successfully")


def update_student():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        id = int(input("Enter Your ID: "))
        name = input("Enter Your Name: ")
        age = int(input("Enter Your Age: "))
        course = input("Enter Your Course: ")

        cursor.execute(
            "UPDATE student SET name = ?, age = ?, course = ? WHERE id = ?",
            (name, age, course, id),
        )

        connection.commit()
        print("Update data successfully")

    except sqlite3.Error as e:
        print("Error: Failed to update student")
        print(f"Error: {e}")

    finally:
        if connection is not None:
            connection.close()
            print("Connection closed successfully")


def delete_student():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        id = int(input("Enter Your Id: "))
        cursor.execute("DELETE FROM student WHERE id = ?", (id,))

        connection.commit()
        print("Delete data successfully")

    except sqlite3.Error as e:
        print("Error: Failed to delete student")
        print(f"Error: {e}")

    finally:
        if connection is not None:
            connection.close()
            print("Connection closed successfully")
