# Class And Object


# class employee:
#      name="sajal"
#      age=29
#      roll_number=12

# print(employee.name)
# print(employee.age)
# print(employee.roll_number)

# class Student:
#      name = "Nikhil"
#      developer =  "Full-Stack Developer"
#      age = 30

# e1= Student()

# print(e1.name)
# print(e1.developer)
# print(e1.age)


# class Company:
#      def __init__(self,name,address,industry):
#           self.name = name
#           self.address = address
#           self.industry = industry

# c1 = Company("Google Inc.","California, USA","technology")
# print(c1.name)
# print(c1.address)
# print(c1.industry)


# class company:
#           def __init__(self,name,address):
#                 self.name = name
#                 self.address = address

# c1 = company("Nikhil","Nashik")

# print(c1.name)
# print(c1.address)




class Employee:
     def __init__(self,name,age,roll_number):
          self.name = name
          self.age = age
          self.roll_number = roll_number

     def display(self):
          print(self.name,self.age,self.roll_number)

e1 = Employee("Nikhil",30,12)
e1.display()


