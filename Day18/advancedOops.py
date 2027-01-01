
# Class

# English: A class is a blueprint for creating objects.

# Hindi: Class एक blueprint या template है, जिसकी मदद से हम Objects बनाते हैं।

# Object

# English: An object is an instance of a class.

# Hindi: Object किसी Class का वास्तविक instance होता है।

# Step 2: Instance Variables
# 1. Definition (English)
# Instance variables are variables that belong to a particular object of a class. Each object has its own separate copy of instance variables.
# परिभाषा (Hindi)
# Instance Variables वे variables होते हैं जो किसी Class के particular Object से संबंधित होते हैं।

# हर Object के पास Instance Variables की अपनी अलग-अलग values होती हैं।



# 1. Encapsulation

# English: Wrapping data and methods together inside a class.

# Hindi: Data और Methods को एक ही Class के अंदर रखना।

# 2. Inheritance

# English: One class can acquire properties and methods from another class.

# Hindi: एक Class दूसरी Class के properties और methods को प्राप्त कर सकती है।

# 3. Polymorphism

# English: One method can behave differently in different situations.

# Hindi: एक ही Method अलग-अलग परिस्थितियों में अलग-अलग व्यवहार कर सकता है।

# 4. Abstraction

# English: Hiding internal implementation details and showing only essential functionality.

# Hindi: Internal implementation को छिपाकर केवल जरूरी functionality दिखाना।


class Employee:

    # Constructor
    def __init__(self, name, salary, department):
        self.name = name
        self.salary = salary
        self.department = department

    # Instance method
    def employee_details(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
        print("Department:", self.department)


# Creating objects
emp1 = Employee("Nikhil", 50000, "IT")
emp2 = Employee("Rahul", 45000, "HR")

# Calling methods
emp1.employee_details()

print("----------------")

emp2.employee_details()



# class methods


class Company:

    company_name = "Makedreams Technologies"

    @classmethod
    def companyData(cls):
        print("company name : ", cls.company_name)

Company.companyData()



class addition:
    
    @staticmethod
    def add(a,b):
        return a + b

    result = add(12,12)
        
    print("This is addition", result)