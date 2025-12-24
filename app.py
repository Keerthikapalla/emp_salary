import numpy as np
import matplotlib.pyplot as plt

# Employee data
employee_ids = np.array(['E101', 'E102', 'E103', 'E104', 'E105'])
salaries = np.array([25000, 30000, 45000, 60000, 55000])

# Display data
print("Employee Salary Details")
print("------------------------")
for i in range(len(employee_ids)):
    print(employee_ids[i], ":", salaries[i])

# Salary analysis
average_salary = salaries.mean()
highest_salary = salaries.max()
lowest_salary = salaries.min()

print("\nSalary Analysis")
print("----------------")
print("Average Salary:", average_salary)
print("Highest Salary:", highest_salary)
print("Lowest Salary :", lowest_salary)

# Count high and low salary employees
high_salary_count = np.sum(salaries >= 50000)
low_salary_count = np.sum(salaries < 50000)

print("\nSalary Category")
print("----------------")
print("High Salary Employees:", high_salary_count)
print("Low Salary Employees :", low_salary_count)

# ✅ Pie Chart - Employee Salary Distribution
plt.pie(
    salaries,
    labels=employee_ids,
    autopct='%1.1f%%',
    startangle=90
)
plt.title("Employee Salary Distribution")
plt.show()
