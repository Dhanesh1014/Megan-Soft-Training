#Employee training records

employee = {
    "name": "Dhanesh",
    "skills": ["Python", "SQL"]
}

# Create shallow copy
employee_backup = employee.copy()

# Modify outer value
employee_backup["name"] = "Ravi"

# Modify nested list
employee_backup["skills"].append("Java")

print("Original Employee:", employee)
print("Copied Employee:", employee_backup)

print("Same Dictionary:",
      employee is employee_backup)

print("Same Skills List:",
      employee["skills"] is employee_backup["skills"])