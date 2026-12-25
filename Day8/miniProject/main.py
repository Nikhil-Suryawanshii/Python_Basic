from employee.details import employee_name
from employee.salary import employee_salary

try:
    print(employee_name())
    print(employee_salary())
except Exception as e:
    print(f"Error: {e}")

