def employee_name():
    try:
         name =  input("Enter Your Name:")
         return name
    except Exception as e:
        print(f"Error: {e}")