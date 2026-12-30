# Employee Registration and Management System

# 1. Integer - Employee ID
employee_id = 101

# 2. Float - Employee salary
salary = 25000.50

# 3. Complex - Electrical equipment impedance
equipment_impedance = 4 + 3j

# 4. String - Employee name
employee_name = "Dhanesh"

# 5. List - Employee skills
skills = ["Python", "SQL", "React"]

# 6. Tuple - Office coordinates
office_location = (17.385, 78.4867)

# 7. Range - Working hours
working_hours = range(10, 18)

# 8. Dictionary - Employee details
employee_details = {
    "name": "Dhanesh",
    "department": "AI/ML",
    "role": "Intern"
}

# 9. Set - Unique technologies
technologies = {"Python", "SQL", "Python", "Java"}

# 10. Frozenset - Fixed company holidays
holidays = frozenset({"Republic Day", "Independence Day"})

# 11. Boolean - Employee active status
is_active = True

# 12. Bytes - Employee document content
document = b"Employee ID: 101"

# 13. Bytearray - Editable document content
editable_document = bytearray(b"ID: 101")

# 14. Memoryview - Access document without copying
document_view = memoryview(editable_document)

# 15. NoneType - Project not yet assigned
assigned_project = None


# Display employee information

print("***** EMPLOYEE INFORMATION *****")

print("Employee ID:", employee_id)
print("Type:", type(employee_id))
print("Immutable\n")

print("Salary:", salary)
print("Type:", type(salary))
print("Immutable\n")

print("Equipment Impedance:", equipment_impedance)
print("Type:", type(equipment_impedance))
print("Immutable\n")

print("Employee Name:", employee_name)
print("Type:", type(employee_name))
print("Immutable\n")

print("Skills:", skills)
print("Type:", type(skills))
print("Mutable\n")

print("Office Location:", office_location)
print("Type:", type(office_location))
print("Immutable\n")

print("Working Hours:", working_hours)
print("Type:", type(working_hours))
print("Immutable\n")

print("Employee Details:", employee_details)
print("Type:", type(employee_details))
print("Mutable\n")

print("Technologies:", technologies)
print("Type:", type(technologies))
print("Mutable\n")

print("Holidays:", holidays)
print("Type:", type(holidays))
print("Immutable\n")

print("Active Status:", is_active)
print("Type:", type(is_active))
print("Immutable\n")

print("Document:", document)
print("Type:", type(document))
print("Immutable\n")

print("Editable Document:", editable_document)
print("Type:", type(editable_document))
print("Mutable\n")

print("Document View:", document_view.tobytes())
print("Type:", type(document_view))
print("Writable:", not document_view.readonly)
print("Mutability depends on underlying data\n")

print("Assigned Project:", assigned_project)
print("Type:", type(assigned_project))
print("Immutable\n")