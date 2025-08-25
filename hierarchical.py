class animal:
    def animal_method(self):
        print("this is animal method")
class dog(animal):
    def dog_method(self):
        print("this is dog method,inherited from animal")
class cat(animal):
    def cat_method(self):
        print("this is cat method,inherited from animal")
class child(dog):
    def child_method(self):
        print("this is child method,inherited from dog and animal")
obj1=animal()
obj2=dog()
obj3=cat()
obj4=child()
obj1.animal_method()
obj2.dog_method()
obj3.cat_method()
obj4.child_method()

