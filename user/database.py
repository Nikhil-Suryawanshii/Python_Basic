import sqlite3


def get_connection():
    connection = sqlite3.connect("users.db")
    print("Database Connected Successfully")
    return connection


def user_create_db():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age INTEGER NOT NULL,
                salary INTEGER NOT NULL,
                department TEXT NOT NULL
            )
        """)

        connection.commit()
        print("Table is created successfully!")

    except sqlite3.Error as e:
        print("Getting database error!")
        print(e)

    finally:
        if connection is not None:
            connection.close()
            print("The connection is closed!")


def insert_user():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        salary = int(input("Enter your salary: "))
        department = input("Enter your department: ")

        cursor.execute(
            "INSERT INTO users (name, age, salary, department) VALUES (?, ?, ?, ?)",
            (name, age, salary, department),
        )

        connection.commit()
        print("data inserted successfully")

    except (sqlite3.Error, ValueError) as e:
        print("Getting db error")
        print(e)

    finally:
        if connection is not None:
            connection.close()
            print("The connection is closed!")


def get_user():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        id = int(input("Enter your id: "))

        cursor.execute("SELECT * FROM users WHERE id = ?", (id,))
        user = cursor.fetchone()

        if user:
            print("data retrieved successfully")
            print(user)
        else:
            print("No user found with this ID.")

    except (sqlite3.Error, ValueError) as e:
        print("Getting db error")
        print(e)

    finally:
        if connection is not None:
            connection.close()
            print("The connection is closed!")


def update_user():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        id = int(input("Enter your id: "))
        name = input("Enter your name: ")
        age = int(input("Enter your age: "))
        salary = int(input("Enter your salary: "))
        department = input("Enter your department: ")

        cursor.execute(
            "UPDATE users SET name = ?, age = ?, salary = ?, department = ? WHERE id = ?",
            (name, age, salary, department, id),
        )

        connection.commit()

        if cursor.rowcount > 0:
            print("Data updated successfully!")
        else:
            print("No user found with this ID.")

    except (sqlite3.Error, ValueError) as e:
        print("Getting db error")
        print(e)

    finally:
        if connection is not None:
            connection.close()
            print("The connection is closed!")


def delete_user():
    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        id = int(input("Enter your id: "))

        cursor.execute("DELETE FROM users WHERE id = ?", (id,))
        connection.commit()

        if cursor.rowcount > 0:
            print("data deleted successfully")
        else:
            print("No user found with this ID.")

    except (sqlite3.Error, ValueError) as e:
        print("Getting db error")
        print(e)

    finally:
        if connection is not None:
            connection.close()
            print("The connection is closed!")
