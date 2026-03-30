class Animal:
  def speak(self):
     print("Animal speaks")

class Dog(Animal):  # Dog inherits from Animal
  def speaks(self):
     print("Dog barks")

dog=Dog()
dog.speaks()  #Calls Dog's speak method