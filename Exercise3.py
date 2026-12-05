shopping_list = ["bread", "milk", "eggs"]

shopping_list.append("rice")
shopping_list.insert(1, "sugar")
shopping_list.remove("milk")

popped_item = shopping_list.pop()

print("Popped item:", popped_item)
print("Final shopping list:", shopping_list)