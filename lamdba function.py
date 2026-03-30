# Write a Python program to sort a list of tuples using Lambda.

a=[5,3,9,10,2,15]
c=sorted(a,key=lambda y:y)
print(c)

# Write a Python program to square and cube every number in a given list of integers using Lambda

square=list(map(lambda x:x**2,c))
print(square)

cube=list(map(lambda x:x**3,c))
print(cube)

# Write a Python program to count the even and odd numbers in a given array of integers using Lambda.

d=[2,4,5,7,9,11,16]
even=len(list(filter(lambda x:x%2==0,d)))
print(even)

even=(list(filter(lambda x:x%2==0,d)))
print(even)

odd=len(list(filter(lambda x:x%2!=0,d)))
print(odd)

odd=(list(filter(lambda x:x%2!=0,d)))
print(odd)


# Write a Python program to add two given lists using map and lambda.

e=[1,3,6]
f=[7,11,4]
g=e+f
print(g)
add=list(map(lambda x,y:x+y,e,f))
print(add)