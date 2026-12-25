# def my_decorator(func):

#     def wrapper():
#         print("Before function execution")

#         func()

#         print("After function execution")

#     return wrapper


# @my_decorator
# def say_hello():
#     print("Hello Python")


# say_hello()



def my_decorator(func):

    def wrapper():
        print("start the calculation")

        func()

        print("completed calculation")

    return wrapper


@my_decorator
def addition():
    print("this is my addition", 20 + 30)


addition()
