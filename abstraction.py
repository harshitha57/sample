# abstraction implemented by abc module and abstract method
from abc import ABC,abstractmethod
class Animal(ABC):
    # class animal is inhereted from ABC :
    @abstractmethod
    def speak(self):
        pass
class Dog(Animal):
    def speak(slef):
        print("dog is barking")
class Cat(Animal):
    def speak(slef):
        print("cat meows")
# creating object for cat and dog:
dog=Dog()
cat=Cat()
dog.speak()
cat.speak()