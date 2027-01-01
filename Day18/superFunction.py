# We can use super() for this.

# English: super() allows a child class to access methods from its parent class.

# Hindi: super() की मदद से Child Class, Parent Class के Methods को Call कर सकती है।

class employee:
    
    def emp_details(self):
        print("This is employee details")

class manager(employee):  
   
    def emp_manager(self):
        super().emp_details()
        print("This is roll manager")
        print("This is date")

obj = manager()
obj.emp_manager()
