# more than one level:
# animal->dog->puppy:

class Animal:
    def animal_method(self):
        print('this is animal method')
class Dog(Animal):
    def dog_method(self):
        print('this is dog method , inherited from animal method')
class Puppy(Dog):
    def puppy_method(self):
        print('this is puppy mehtod, inherited form dog, has all the proprties of animal and dog')

# creating objects:
obj1=Animal()
obj2=Dog()
obj3=Puppy()
obj1.animal_method()
obj2.dog_method()
obj3.puppy_method()