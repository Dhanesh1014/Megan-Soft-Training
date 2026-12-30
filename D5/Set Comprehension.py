#Recruitment skill matching

candidates = [
    ("Dhanesh", "Python"),
    ("Ravi", "Java"),
    ("Prasanna", "Python"),
    ("Harshitha", "SQL"),
    ("Dhanesh", "Python"),
    ("Alekhya", "Python")
]

python_candidates = {
    name
    for name, skill in candidates
    if skill == "Python"
}

print("Python Candidates:", python_candidates)
print("Total Eligible Candidates:", len(python_candidates))
