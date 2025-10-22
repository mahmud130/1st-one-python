class accoutn():
    def __init__(self,bal,acc):
        self.balance = bal
        self.account = acc
    def credit(self,ammount):
        self.balance += ammount
        print("taka",ammount,"credited")
        print("your account balance is :",self.balance)
    def debit(self,ammount):
        self.balance -= ammount
        print("taka",ammount,"debited" )
        print("your account balance is :",self.balance)
    def t_balance(self):
        return self.balance
account = accoutn(10000,325345)
account.credit(100)
account.debit(200)
 