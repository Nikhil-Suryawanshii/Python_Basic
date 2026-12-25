# 1. What is the reduce() function?
# The reduce() function processes all elements in a list and combines them into a single result.
# - English: It repeatedly applies a function to elements and produces one final value.



from functools import reduce


numbers = [10, 20, 30, 40, 50]


salResult = reduce(lambda a,b:a if a > b else b, numbers)

print(salResult)

result = reduce(lambda a,b:a+b,numbers)

print(result)


salaries = [25000, 15000, 45000, 35000, 20000]

salResults = reduce(lambda a,b:a if a < b else b, salaries)

print(salResults)