import sqlite3

def student_insert(name,age,course):

    connection = sqlite3.connect("student_db.db")

    cursor = connection.cursor()

    cursor.execute("""INSERT INTO student (name, age, course) VALUES (?, ?, ?) """ ,(name, age, course))

    connection.commit()

    print("data inserted successfully")

    connection.close()

student_insert("Kashvi",11,"school")