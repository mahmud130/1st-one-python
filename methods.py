#Methods are functions that belong to objects
class student():
     
    def __init__(self,name,marks):
        self.name = name  
        self.marks = marks
    def welcome(self):
        print("welcome student",self.name)
    
    def get_marks(self):
        return self.marks
wala = student("mahmud",19)
print(wala.name, wala.marks)
wala.welcome()
print(wala.get_marks())