from abc import ABC, abstractmethod

class Animal(ABC):  # Abstarct class
  @abstractmethod
  def speak(self):
     pass  # Must be defined in child classes

class Dog(Animal):  # Dog inherits from Animal
  def speak(self):
     print("Dog barks")

dog=Dog()
dog.speak()  #Calls Dog's speak method