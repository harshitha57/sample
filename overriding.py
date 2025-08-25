# super class:
class Animal:
    def speak(self):
        print("speak method")
# first sub class:
class Dog(Animal):
    def speak(self):
        print("bark")
# second sub class:
class Cat(Animal):
    def speak(self):
        print("meow")
obj1=Animal()
obj2=Dog()
obj3=Cat()
obj1.speak()
obj2.speak()
obj3.speak()
