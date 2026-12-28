# Step 1: Variable Scope Revision
# 1. Definition
# English:

# Variable scope defines where a variable can be accessed and used in a Python program.

# हिंदी:

# Variable Scope का मतलब है कि Python program में किसी variable को कहाँ-कहाँ access और use कर सकते हैं।
# 2. Types of Variable Scope
# Python में मुख्य रूप से चार scopes होते हैं:
# 1. Local Scope
# 2. Enclosing Scope
# 3. Global Scope
# 4. Built-in Scope

# 1. Local Scope
def student_details():
    name = "Nikhil"
    print("Student Name:", name)

student_details()


# 4. Global Scope
company = "Makedreams Technologies"

def employee_details():
    print("Company:", company)

employee_details()

print("Outside:", company)


# 5. Enclosing Scope
# English: A variable defined inside an outer function and accessed inside an inner function belongs to the enclosing scope.

# हिंदी: जब एक function के अंदर दूसरा function होता है, तो outer function के variables को inner function में access किया जा सकता है। इसे Enclosing Scope कहते हैं।

def outer_function():

    name = "Nikhil"

    def inner_function():
        print("Name:", name)

    inner_function()

outer_function()



# 6. Built-in Scope
# English: Built-in scope contains Python's predefined functions and names.

# हिंदी: Python में पहले से मौजूद functions और names को Built-in Scope कहते हैं।


print("Hello Python")

numbers = [10, 20, 30]

print(len(numbers))
print(sum(numbers))