class Add:
    def addition(self,*args):
        return sum(args)
    def minimum(self,*args):
        return min(args)
obj1=Add()
print(obj1.addition(1,2))
print(obj1.addition(1,2,3))
print(obj1.addition(1,2,3,4,5,6,7,8,9,10))
print(obj1.minimum(10,13,67,80,99))