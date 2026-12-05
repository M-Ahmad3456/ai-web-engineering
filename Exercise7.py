a = [1, 2, 3]
b = a
c = a.copy()

a.append(4)

print("a =", a)
print("b =", b)
print("c =", c)

# b changed because b and a refer to the same list in memory.
# c did not change because c is a separate copy of the list.