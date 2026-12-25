import sqlite3

def get_connection():
    connection = sqlite3.connect("students_db.db")
    return connection


def create_table():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
     CREATE TABLE IF NOT EXISTS students(
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     name TEXT NOT NULL,
     age INTEGER NOT NULL,
     course TEXT NOT NULL
     )
    """)

    connection.commit()

    print("Create table Successfully")

    connection.close()


def insert(name, age, course):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
     INSERT INTO students (name, age, course) VALUES(?, ?, ?)""",(name, age, course))

    connection.commit()

    print("Insert data in table Successfully")

    connection.close()


def view():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    student_data = cursor.fetchall()

    for student in student_data:
         print(student)
    
    print("view data Successfully")

    connection.close()


def update(name, age, course, id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
    UPDATE students SET name=?, age=?, course=? WHERE Id =?""",(name, age, course, id))

    connection.commit()

    print("Update data in table Successfully")

    connection.close()



def delete(id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("DELETE FROM students WHERE id = ?",(id, ))

    connection.commit()
    
    print("Delete data Successfully")

    connection.close()