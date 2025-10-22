#Abstraction = Hidinthe implementation details of a class and only showing the essetial features to the user.
#Encapsulation = Wrapping data and functions into a single unit(object)class car():
class car():
def __init__(self):
    self.start = False
    self.clutch = False
    self.brk = False
    print("car is stop")
def car_start(self):
    self.start = True
    self.clutch = True
    self.brk = True
    print("car started ............")
carr = car()
carr.car_start()