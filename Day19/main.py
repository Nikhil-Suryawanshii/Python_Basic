# Create a file

# file = open("employee.txt","w")

# file.write("Employee Name: Nikhil")
# file.write("\nEmployee Age: 29")
# file.write("\nEmployee Department: IT")
# file.write("\nEmployee Salary: 50000")

# file.close()

# print("File created successfully")


# file = open("employee.txt","r")

# data = file.read()

# print("The data is retrived here \n ",data)


file = open("company.txt","w")

file.write("Company : Makedreams Technologies")
file.write("\n Employee : Nikhil")
file.write("\n Role : Python Developer")
file.write("\n Experience : 5 Years")

print("Data is write succesfully")

file.close()

print("file closed")



# read file

file = open("company.txt","r")

company_data = file.read()

print(company_data)

file.close()

print("file closed")



# readline file

file = open("company.txt","r")

company_data = file.readline()

print("readline data")

print(company_data)

file.close()

print("file closed")



# readlines file

file = open("company.txt","r")

company_data = file.readlines()

print("readlines data")

print(company_data)

file.close()

print("file closed")