class bankaccount:
    def __init__(self,acc_no,name,acc_type,balance):
        self.acc_no=acc_no
        self.name=name
        self.acc_type=acc_type
        self.balance=balance
    def deposit(self,amount):
        self.balance+=amount
        print("Deposited amount:",amount)
        print("Current balance:",self.balance)
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print("Withdrawn amount:",amount)
            print("Current balance:",self.balance)
        else:
            print("Insufficient balance")
    def display(self):
        print("Account number:",self.acc_no)
        print("Name:",self.name)
        print("Account type:",self.acc_type)
        print("Balance:",self.balance)
b=bankaccount(101,"Megha","Savings",50000)
b.display()
b.deposit(2000)
b.withdraw(1000)




        



              
