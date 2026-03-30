class Cat:
    def speak(self):
        print("Meow")

class Dog:
    def speak(self):
        print("Woof")

animals= [Cat(), Dog()]

for ob in animals:
    ob.speak()  # Different behavior based on object type