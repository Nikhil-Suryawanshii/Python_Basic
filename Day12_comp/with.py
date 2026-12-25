name = "Nikhil" 
age = 29
course = "Python"

with open("newFile.txt", "w") as file:

    file.write(f"\n name : {name}")
    file.write(f"\n age : {age}")
    file.write(f"\n course : {course}")

print("Data Updated Successfully")