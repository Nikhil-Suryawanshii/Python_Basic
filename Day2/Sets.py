# What is a Set?

# A set is used to store unique values.

# It automatically removes duplicate values.

numbers = {10, 20, 30, 10, 20}

print(numbers) # print the set


# 1. add() function

numbers.add(40)

print(numbers)

# 2. remove() function

numbers.remove(40)

print(numbers)

# 3. discard() function

numbers.discard(10)

print(numbers)

# 4. clear() function

numbers.clear()

print(numbers)


# 5. union() function

numbers1 = {10, 20, 30, 40, 50}
numbers2 = {40, 50, 80, 90, 100}

numbers3 = numbers1.union(numbers2)

print(sorted(numbers3))

numbers3 = numbers1.intersection(numbers2)

print(numbers3)


numbers3 = numbers1.difference(numbers2)

print(numbers3)

numbers3 = numbers1.symmetric_difference(numbers2)

print(numbers3)
