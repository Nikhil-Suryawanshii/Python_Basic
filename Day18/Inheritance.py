
# class Parent:

#     def parentM(self):
#         print("This is parent method")

# class Child(Parent):
      
#       def childM(self):
#         print("This is child class")

# obj = Child()

# obj.parentM()
# obj.childM()



class Employee:

    def  __init__(self, name, salary):
        self.name = name
        self.salary = salary


    def employee_details(self):
        print("Name : ", self.name)
        print("salary :", self.salary)
    
class Developer(Employee):

        def employee_lang(self):
            print("Employee Lang : PHP")


obj = Developer("Nikhil", 50000)

obj.employee_details()
obj.employee_lang()
