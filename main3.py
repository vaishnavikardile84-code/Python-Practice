from EmployeePackage.employee_details import employee_info
from EmployeePackage.employee_salaryy import calculate_salary

details = employee_info("vaish", 21 , "mca")
print(details)

salary = calculate_salary(5000 , 50000)
print(salary)