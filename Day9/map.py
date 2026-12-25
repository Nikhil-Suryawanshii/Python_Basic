# 1. What is the map() function?
# The map() function applies a function to every item in an iterable (such as a list).

# Simple English: It processes every element in a list using a given function.



# numbers = [1, 2, 3, 4, 5]

# def square(num):
#     return num * num

# result = map(square, numbers)

# print(list(result))



# result = map(lambda num:num * num, numbers)
# print(list(result))



# def square(number):
#     return number * number


# numbers = [2, 4, 6, 8, 10]

# languages = ["python", "java", "react"]

salary = [10000, 20000, 30000, 40000, 50000]

# number = map(square,numbers)
# print(list(number))

# number = map(lambda num: num * num, number)
# number = map(lambda numbers: numbers * 2, numbers)

number = map(lambda salary: salary + (salary * 10 / 100), salary)

# lang = map(lambda salary: salary.upper(), languages)

# print(list(number))

# print(list(lang))


print(list(number))

