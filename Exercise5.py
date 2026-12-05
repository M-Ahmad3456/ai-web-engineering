numbers = range(1, 16)

even = [num for num in numbers if num % 2 == 0]
odd = [num for num in numbers if num % 2 != 0]

print(even)
print(odd)