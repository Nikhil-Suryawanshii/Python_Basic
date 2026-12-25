# def Hello():

#     print("Hello, World!")

# Hello()



# def add(a,b):
#     print("This is my Adding of two numbers",a+b)

# add(10,20)

# def square(number):
#     return number * number

# print(square(5))


# project on employee management system


employees = []

def emp_add(id,name,salary):
    employee = {
        "id" : id,
        "name" : name,
        "salary" : salary,
    }
    
    employees.append(employee)

    print("employee added successfully")


emp_add(1, "John", 10000)


def display_employees():
    for employee in employees:
        print(employee)


def update_salary(id, name, salary):
    for employee in employees:
        if employee["id"] == id:
            employee["salary"] = salary
            employee["name"] = name
            print(f"salary updated successfully for {employee['name']}")
            break
        else:
            print("employee not found")

update_salary(1, "Karan", 40000)


def delete_employee(id):
    for employee in employees:
        if employee["id"] == id:
            employees.remove(employee)
            print(f"employee deleted successfully for {employee['name']}")
            break
        else:
            print("employee not found")

delete_employee(1)

display_employees()