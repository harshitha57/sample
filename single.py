#  single inheritance:
# one parent class: one child class:

class parent:
    def patent_method(self):
        print("this is parent class")

class child(parent):
    # child class is inherited form parnet class
    def child_method(self):
        print("this is child class inherited form parent class")
obj1=child()
obj1.child_method()
obj1.patent_method()