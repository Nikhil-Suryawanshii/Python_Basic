# A Lambda function is a small anonymous function (a function without a name).

# num = lambda a,b:a+b
# print(num(1,2))



# num = lambda num: num * num 
# print(num(5))



# numbers = [1, 2, 3, 4, 5]

# def square(num):
#     return num * num

# result = map(square, numbers)

# print(list(result))



def adding(a, b):
    return a + b

print(adding(3, 2))


adding = lambda a, b : a + b

print(adding(3, 2))



number = 2

check = lambda number: "Even" if number % 2 == 0 else "odd"

print(check(number))