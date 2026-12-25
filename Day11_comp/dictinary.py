student = {
   "name":"Nikhil",
   "age": "29",
   "course": "Python",
   "city": "Nashik",
   "skills":["IT","Science","Arts"]
}

# student.update({
#    "age": 32,
#    "city": "Mumbai"
# })

# print(student["name"])

# print(student.get("course"))

# print(student.get("ages"))

# print(student["skills"])

# student["married"] = "Yes" 

# student.pop("age")

# del student["course"]

# student.popitem()

# for key in student:
   # print(key)


# for value in student.values():
#    print(value)


for key, value in student.items():
   print(f"{key}: {value}")




# numbers = [1,2,3,4,5]

# square = {}

# for number in numbers:
   
#    square[number] = number ** 2

# print(square)

# {1,2,3,4,5}