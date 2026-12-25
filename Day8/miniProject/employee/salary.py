def  employee_salary():
    try:
        salary = input("Enter Your Salary:")
        return salary
    except Exception as e:
        print(f"Error: {e}")