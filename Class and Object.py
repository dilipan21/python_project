"""
class car:
    brand = "BMW"
    color = "Red"
    def start(self):
        print("Brand car Started")

car1 = car()
car1.start()
"""

class car:
    
#constructor
    def __init__(self,brand,color):
        self.brand = brand
        self.color = color

#class member function
    def start(self):
        print(self.brand,"car started", self.color)


car2 = car("honda","green")
car2.start()
car3 = car("benz","yellow")
car3.start()
