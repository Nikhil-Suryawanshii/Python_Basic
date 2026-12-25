from db import get_connection

connection = get_connection()

cursor = connection.cursor()


cursor.execute("SELECT * FROM employee")

employees = cursor.fetchall()

for employe in employees:
   print(f"employe {employe[0]} {employe[1]} {employe[2]} {employe[3]}")


   if employe == []:
      print("No data found")
      break
   
connection.close()