# 1. What is *args?
# *args allows a function to accept multiple positional arguments without defining each parameter separately.

# Hindi: Jab humein nahi pata ki function mein kitne arguments pass honge, tab hum *args use karte hain.


# def add(*args):
#     return sum(args)

# print(add(1, 2, 3, 4, 5))


def add(*args):
     total = 0
    
     for number in args:
       total += number

     return total

print(add(12, 23, 34))

print(add(12, 23, 34, 45, 56, 67, 78, 89, 90))




# def add(*args):
#     return sum(args)

# print(add(12, 23, 34))






# def largest_number(*args):
#     largest = args[0]

#     for number in args:
#         if number > largest:
#             largest = number

#     print("Largest Number:", largest)

# largest_number(12,10,13,4,5,3,1)


# def employee_details(**kwargs):
  
#    for key, value in kwargs.items():

#       print(key, ":", value)

# employee_details(
#     emp_name = "raj",
#     age = 23,
#     salary = 30000,
#     location = "mumbai"
# )




def employee_details(**kwargs):
  
   for key, value in kwargs.items():
       
       print(key, ":", value)

employee_details(
   name = "Nikhil",
   age = 24,
   department="IT",
   location="Mumbai"
)




