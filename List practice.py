# Perform following operations on given list
# Access Elements: Print the third element.

a= ["Apple", "Banana", "Mango", "Grapes", "Orange"]
print(a[2])

# List Length: Print the number of elements in the list

print(len(a))

# Check if Empty: Write a code to check is list empty.

b=len(a)
if b==0:
    print("List is empty")
else:
    print("List is not empty")

# Perform following list manipulation operations on given list
# Change Element: Change the second element of a list to 200 and print the updated list.

a[1]=200
print(a)

# Append Element: Add 600 o the end of a list and print the new list.

a.append(600)
print(a)

# Insert Element: Insert 300 at the third position (index 2) of a list and print the result.

a.insert(2,300)
print(a)

# Remove Element (by value): Remove 600 from the list and print the list.

a.remove(600)
print(a)

# Remove Element (by index): Remove the element at index 0 from the list print the list.

a.pop(0)  # remove using the index in the list
print(a)  

