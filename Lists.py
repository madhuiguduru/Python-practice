fruits = ["apple", "banana", "cherry"]
print(fruits[0])
#  # Output: apple
fruits.append("orange") # Adding an item
print(fruits)
# Output: ['apple', 'banana', 'cherry', 'orange']
# Lists (Advanced Operations):
# Lists are one of the most important data structures in Python. You can perform
# various operations on them.
# ● Slicing: Extract a portion of a list.
numbers = [1, 2, 3, 4, 5]
print(numbers[1:4]) # Output: [2, 3, 4]
# ● List Comprehension: A compact way to create lists.
squares = [x**2 for x in range(5)]
print(squares) # Output: [0, 1, 4, 9, 16]
# ● Sorting and Reversing:
numbers = [5, 2, 9, 1]
numbers.sort() # Sorting the list in ascending order
print(numbers) # Output: [1, 2, 5, 9]
numbers.reverse() # Reversing the list
print(numbers) # Output: [9, 5, 2, 1]