# def my_name():
#     print('Nikhil Suryawanshi')


# my_name()


# Function with parameter

# def greet(name, age):
#     print(f"{name} is {age}")


# greet("Nikhil",29)



# Function with parameter

# def greet(name, age, department):
#     print(f" Name : {name}")
#     print(f" Age : {age}")
#     print(f" Department : {department}")

# greet("Nikhil",29,"IT")

# print("*******************************")

# greet("Chitra",32,"Php")


# KeyWords Arguments

# def student_details(name, age, department):
#     print(f" Name : {name}")
#     print(f" Age : {age}")
#     print(f" Department : {department}")

# student_details(
#     department ="Php",
#     name = "Nikhil",
#     age = 29
# )



# Default Argument

# def employee_details(name, department ="IT"):
#     print(f"name: {name}")
#     print(f"name: {department}")


# employee_details("Nikhil")
# employee_details("Nikhil", "Php")



# *args

# def stud_marks(*marks):
#       print(marks)

# stud_marks(1,2,3,4,5,6,7,8,9) 


# def stud_marks(*marks):

#     for mr in marks:
#         print(mr)

# stud_marks(1,2,3,4) 


# def employee_details(name, *marks):
#     print("name",name)
#     print("marks",marks)
#     print("marks sum",sum(marks))

# employee_details("Nikhi",1,2,3,4)


# **kwargs

# def  keywords_args(**kwargs):
#     for key, value in kwargs.items():
#             print(key, ":", value)

# keywords_args(
#     name = "Nikhil",
#     age = 29,
#     department = "IT"
# )


# return value

# def addition(a,b):
#     result = a + b
#     return result

# total = addition(12,12)

# print(total)

# def outer_function():

#     name = "nikhil"
#     salary = 5000
    
#     def inner_function():
#         print(f"name:{name}")
#         print(f"salary:{salary}")

#     inner_function()

# outer_function()

# addition = lambda a,b : a + b

# print(addition(10,20))      


# square = lambda  number :  number * number
# print(square(5))


# check_number = lambda number : "even" if number % 2 == 0 else "odd"
# print(check_number(10))
# print(check_number(7))


# map function

# def squares(number):
#     return number * number

# numbers = [1,2,3,4,5]

# result = map(squares, numbers)

# print(list(result))


# filter 

# numbers = [1,2,3,4,5,6,7,8]

# result = filter(lambda number: number % 2 == 0 , numbers)

# print(list(result))



# reduce

from functools import reduce

numbers = [1,2,3,4,5,6,7,8]

result = reduce(lambda a, b : a + b , numbers)

print("result", result)
