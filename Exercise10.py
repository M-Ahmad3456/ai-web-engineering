students = [("Ali", 85), ("Sara", 92), ("Ahmed", 76), ("Hina", 64)]

# 1. Print each student and their marks
for name, marks in students:
    print(name, "scored", marks)

# 2. Find the topper
topper = max(students, key=lambda student: student[1])
print("Topper:", topper[0], topper[1])

# 3. Find students who passed (marks 70 or above)
passed = []

for name, marks in students:
    if marks >= 70:
        passed.append(name)

print("Passed:", passed)