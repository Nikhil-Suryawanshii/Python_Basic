number = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result = []

for i in number:
    result.append(i * i)

even_numbers = [num for num in number if num % 2 == 0]

print(result)
print(even_numbers)
# same thing with list comprehension
result2 = [i * i for i in number]
print(result2)




names = ["Nikhil", "Kashvi", "Chitra", "Chinchu"]


lengthCount = {name:len(name) for name in names}

print(lengthCount)