class account():
    def __init__(self,bal,acc):
        self.balance = bal
        self.account_no = acc
    #debit method
    def debit(self,amount):
        self.balance -= amount
        print("Taka",amount,"was debited")
        print("total balance = ", self.t_balance())
    def credit(self,amount):
        self.balance += amount
        print("Taka",amount,"was credited")
        print("total balance = ",self.t_balance(),)
    def t_balance(self):
        return self.balance

acc_1 = account(3000, 1234456)
acc_1.debit(100)
acc_1.credit(300)
