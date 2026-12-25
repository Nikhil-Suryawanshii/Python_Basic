# try:
#     a = 10
#     b = 2

#     result = a / b

#     print(int(result))

# except:
#     print("Something went wrong")





# try:
#     num1 = int(input("Enter a number first:"))
#     num2 = int(input("Enter a number second:"))

#     result = num1 /num2

#     print(int(result))

# except ZeroDivisionError:
#     print("Error: Division by zero")

# except ValueError:
#     print("Error: Invalid input")

# except Exception as e:
#     print(f"Error: {e}")



# try:
#     num1 = 10
#     num2 = 0

#     result = num1 / num2

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# finally:
#     print("Program execution completed")


# 6. What is raise?
# The raise keyword allows us to generate an exception manually.


# age = 15

# if age < 18:
#     raise ValueError("You are not eligible")

# print("You are eligible")