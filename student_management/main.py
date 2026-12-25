from database import create_table
from database import create_student
from database import view_student
from database import update_student
from database import delete_student

create_table()


create_student("Nikhil", 25, "Python")
create_student("Rahul", 24, "Java")
create_student("Amit", 23, "PHP")

view_student()


update_student()

delete_student()