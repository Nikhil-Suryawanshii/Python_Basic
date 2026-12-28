# # def display_student_info(name, age, course):
    
# #      print(f"This is my name: {name} , This is my age: {age}, my current course: {course} ")


# # display_student_info("nikhil",29,"Python")



# # def subjects(sub1, sub2, sub3):

      
# #       print("This is my subjects: {sub1}, {sub2}, {sub3} ")
      

# #       total = sub1 + sub2 + sub3

# #       print(f"This is my total: {total} ")

# #       average = total / 3

# #       print(f"This is my average: {average} ")

# #       if average > 50:
# #         print("You are passed")
# #       else:
# #         print("You are failed")


# # subjects(50, 60, 70)


# # def largest_number(num1):
# #     if num1 > 80:
# #         print(f"{num1} Is larger than 80")
# #     elif num1 > 60:
# #         print("Is larger than 60")
# #     else:
# #         print("Is not larger than 60")

# # largest_number(90)




# def find_smallest(num1, num2, num3):

#    if num1 <= num2 and num1 >= num3:
#       print(f"{num1} This is a small number")

#    elif num2 <= num1 and num2 >= num3:

#        print(f"{num2} This is a small number")

#     else:
#       print(f"{num3 }This is a small number")


# find_smallest(20, 10, 30)




# def salary_details(salary):
   
#   if salary > 30000:
#      print("Good Salary")
#   else:
#      print("Not Good Salary")

# salary_details(40000)

# class StudentDetails:
 
#   def student_details(self, name, age, course):
  
#     if age >= 18:
#       print("Your are eligible these belowing your details")
#       print(f" My name is {name}")
#       print(f" My age is {age}")
#       print(f" My course is {course}")

#     else:
#       print("Your not eligible")

# student = StudentDetails()
# student.student_details("Nikhil",29,"IT")



# def student_details(name, subject, marks):

#   if marks >= 70:
#      print(f"{name} passed Python with {marks}")
#   else:
#      print(f"{name} your not passed")

# student_details("Nikhil", "Python", 75)



# def student_details(name, age, subject):
    
#   if age >= 18 and subject >= 70:
#      print(f"{name} your eligible")
#   else:
#      print(f"{name} your not eligible for this course")

# student_details("Nikhil", 29, 73)



# def calculate_student_result(name, subject, marks):
  
#   if marks >= 90:
#       result = "Excellent"
#   elif marks >= 70:
#       result = "Very Good"
#   elif marks >= 40:
#       result = "Passed"
#   else:
#       result = "Failed"

#   print("--------------------------------") 
#   print(f"Student Name: {name}")
#   print(f"Subject: {subject}")
#   print(f"Marks: {marks}")
#   print(f"Result: {result}")
#   print("--------------------------------")
    
# calculate_student_result("Nikhil", "Python", 75)



def display_student_result(product, price, quantity):

  total_price = price * quantity
  print("--------------------------------------")
  print(f"Product : {product}")
  print(f"Price : {price}")
  print(f"Quantity : {quantity}")
  print(f"totalPrice : {total_price}")
  print("--------------------------------------")


display_student_result("Apple",5000,2)
display_student_result("Dell",3000,3)
display_student_result("Hp",4000,4)
display_student_result("Asus",8000,5)
