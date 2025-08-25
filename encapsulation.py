# encapsulation:
class Bank:
    def __init__(self,balance):
        self.balance=balance
        # balance is my projected attribute
    
    def deposit(self,amount):
        if(amount>0):
            self.balance=self.balance+amount
        else:
            print("error occured")
    
    def check_balance(self):
        return self.balance

obj1=Bank(10000)
obj1.deposit(2000)
print(obj1.check_balance())