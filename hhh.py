class stu():
    def __init__(self,bal,acc):
        self.balance = bal
        self.acount = acc
    def credit(self,amount):
        self.balance += amount
        print("credited",amount)
        print("your balance is:",self.balance
        )

    def debit(self,amount):
        self.balance -= amount
        print("credited",amount)
        print("your balance is:",self.balance)

    def t_bal(self):
        return self.balance


stt = stu(1000,233343)
stt.credit(100)
stt.debit(200)