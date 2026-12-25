# number = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# result =  filter(lambda num: num % 2 == 0, number)

# print(list(result))



# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# result = filter(lambda x: x % 2 == 0, numbers)

# print(list(result))'




numbers = [10, 15, 20, 25, 30, 35, 40]

result =  filter(lambda x: x%2 !=0 , numbers)

print(list(result))



salaries = [20000, 25000, 35000, 40000, 50000]

salaryResult = filter(lambda salary: salary>30000, salaries)

print(list(salaryResult))


names = ["Raj", "Nikhil", "Amit", "Priyanka", "Rahul"]

nameResult = filter(lambda name: len(name) > 5, names)

print(list(nameResult))