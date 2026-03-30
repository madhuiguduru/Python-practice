class Car:
#Class attribute(shared by all cars)
 wheels=4 
#Constructor(used to create objects)
 def __init__(self, brand, model):
    self.brand=brand #Instance attribute
    self.model=model # Instance attribute
    

#Method(action)
 def display_info(self):
  print(f"{self.brand} {self.model} has {self.wheels} wheels")

# Creating an object of class Car
my_car= Car("Toyota", "Corolla")

# Calling a method
my_car.display_info()

# Using the created object
print(f"{my_car.brand} {my_car.model} has {my_car.wheels} wheels")

class Car1:
  wheels=4 
#Constructor(used to create objects)
  def __init__(self):
     self.brand= "Mahindra" #instance attribute
     self.model= "XUV 3XO"  #instance attribute

#Method(action)
  def display_info(self):
   print(f"{self.brand} {self.model} has {self.wheels} wheels")

# Creating an object of class Car
my_car = Car1()

# Calling a method
my_car.display_info()

# Using the created object
print(f"{my_car.brand} {my_car.model} has {my_car.wheels} wheels")


# class Dog:
#  species = "Canine"  # Class attribute
#  def __init__(self, name, age):
#      self.name = name  # Instance attribute
#      self.age = age  # Instance attribute

# # Creating an object of the Dog class
# dog1 = Dog("Buddy", 3)

# print(dog1.name)  
# print(dog1.species)


