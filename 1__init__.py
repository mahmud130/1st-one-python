class hello():
    #default constructors
    def __init__ (self):
        pass
    #parameterized constructors
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        print("jjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjjj")
student = hello("Mahmud",34)
print(student.name, student.marks)

student_1 = hello("Me",99)
print(student_1.name, student_1.marks)