# Looping and Conditions


#1.for loop  = Employee payroll calculation

salaries = [25000, 30000, 35000, 40000, 45000]

total_salary = 0

for salary in salaries:
    total_salary = total_salary + salary
    print("Employee Salary:", salary)

print("Total Salary Expenditure:", total_salary)
print("Average Salary:", total_salary / len(salaries))


#2. while loop = Mobile battery monitoring

battery = 100

while battery > 0:

    print("Battery Percentage:", battery, "%")

    battery = battery - 20

print("Battery Percentage:", battery, "%")
print("Phone Switched Off")

