class student():
    @staticmethod #decorator
    def hello():
        print("I love you")
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        avg  = sum/3
        print("hi",self.name,"your avg score is:",avg)
        

stu = student("mahmud",[86,56,90])
stu.get_avg()
stu.hello()