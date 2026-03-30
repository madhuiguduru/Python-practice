# a=(5,12,(11,1,32),13,12.5,12.5,True)
#         # 0 1  2 
# #  0  1    2       3   4    5   6 
# print(a)
# print(a[2][2])
# print(a[::-1])

# Exercise 1: Perform Basic Tuple Operations
# Create a Tuple: Create a tuple named my_tuple containing the numbers 1, 2, 3, 4, and 5.

a=(1, 2, 3, 4, 5)
print(a)

# Access Elements: Access and print the third element of my_tuple.

print(a[2])

# Tuple Length: Find and print the length of my_tuple.

b=len(a)
print(b)

# Exercise 2: Tuple Repetition

c=(1, 2, 2, 3, 4, 5.5, 5.5)
d=c*3
print(d)

# Exercise 3: Slicing Tuples

e=(1, 2, 5, 7, 9.5)
print(e[1:4])

# Exercise 4: Reverse the tuple

print(e[::-1])

# Exercise 5: Access Nested Tuples

f=(1, 2, 3, (4, 5, 6), True, 10.5)
print(f[3][1])

# Exercise 6: Create a tuple with single item 50

g=(50,)
print(g)

# Exercise 7: Unpack the tuple into 4 variables

h=(10, 11, 23, 17)
a, b, c, d=h
print(a)
print(b)
print(c)
print(d)

# Exercise 8: Swap two tuples in Python

t1=(20, 22, 26, 27)
t2=(30, 33, 36, 39)
t1, t2=t2, t1
print(t1)
print(t2)


# Exercise 9: Copy Specific Elements From Tuple

m=t1[1]
print(m)

# Exercise 10: List to Tuple

n=[1, 2, True, "Hari"]
s=tuple(n)
print(s)