marks = [78, 92, 65, 88, 54]

total = 0
count = 0

highest = marks[0]
lowest = marks[0]

for mark in marks:
    total += mark

    if mark > highest:
        highest = mark

    if mark < lowest:
        lowest = mark

    if mark > 70:
        count += 1

average = total / len(marks)

print("Total:", total)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)
print("Marks above 70:", count)