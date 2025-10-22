 
#Multi-level Inheritance
class car:
    @staticmethod
    def start():
        print("Car started....")
    def stop():
        print("Car stopped.....")
class MyCar(car):
    def __init__(self,brand):
        self.brand = brand
class Lamborgini(MyCar):
    def __init__(self,type):
        self.type = type
         

car1 = Lamborgini("disel")
 #Multiple Inheritance
class A:
    varA = "Hello A"
class B:
    varB = "Hello B"
class C:
    varC = "Hello C"
class D(A,B,C):
    varD  = "Welcomoe to vaiabe D"
cc = D()
print(cc.varA)
print(cc.varB)
print(cc.varC)
print(cc.varD)