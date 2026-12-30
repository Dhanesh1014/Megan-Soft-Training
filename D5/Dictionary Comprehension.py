# Student examination results

students = {
    "Dhanesh": 85,
    "Ravi": 30,
    "Prasanna": 75,
    "Harshitha": 95,
    "Kiran": 25
}

passed_students = {
    name: marks
    for name, marks in students.items()
    if marks >= 40
}

failed_students = {
    name: marks
    for name, marks in students.items()
    if marks < 40
}

print("Passed Students:", passed_students)
print("Failed Students:", failed_students)