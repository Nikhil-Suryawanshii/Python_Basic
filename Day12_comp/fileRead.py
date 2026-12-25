# file = open("newFile.txt", "r")

# print(file.read())

# single readline below 
# print(file.readline())

# data = file.readlines()

# print(data)

# file.close()


try:
    with open("newFile.txt", "r") as file:
        data = file.read()
        print(data)

except FileNotFoundError:
        print("File not found")

finally:
       print("The File Operation Completed")