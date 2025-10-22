class student():
    college_name = "Tilna degree college"
    name = "anonymous" #calss attribute
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
wala = student("mahmud",19)
print(wala.name, wala.marks)