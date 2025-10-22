class Car():
    color = "balck"
    @staticmethod
    def start():
        print("Car started......")
    @staticmethod
    def stop():
        print("Car stopped.........")
class AmarCar(Car):
    def __init__(self,name):
        self.name = name
#car1 = AmarCar("Toyota")
#print(car1.start())
#print(car1.name)
#print(car1.color)
car2 = Car()
print(car2.color)
 
