# file = open("FileHandling.py","r")

# data = file.readlines()

# print(data)

# file.close()

# file = open("FileHandling.py", "a")

# file.write("Hello Python")

# file.close()

# file = open("FileHandling.py", "r")

# print(file.read())

# Hello Python


try:
    name = input("Enter Your Nmae:")
    email = input("Enter Your Email:")
    phone =  input("Enter Your Phone Number:")

    with open("FileaHandling.py","w") as file:
        
        file.write(f"Name: {name}\n")
        file.write(f"Email: {email}\n")
        file.write(f"Phone: {phone}\n")

    print("Data saved successfully")

except Exception as e:
    print(f"Error: {e}")
