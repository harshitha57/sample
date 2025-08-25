#class example

class car:
    def __init__(self,make,model,year):
        self.make=make
        self.model=model
        self.year=year
    def display_info(self):
        print(f"{self.year} {self.make} {self.model}")
obj=car('inova','crysta',2018)
obj.display_info()
