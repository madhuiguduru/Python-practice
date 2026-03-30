try:
    x=10/0
except ZeroDivisionError:
    print("Cannot divide by 0")
else:
    print("Division is successful")
finally:
    print("Operation is successful")