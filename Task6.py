class Account:
    balance=1000
    class SavingsAccount:
        def __init__(self, balance):
            self.balance=balance
        def deposit(self, amount):
            self.balance+=amount
            print("Deposited:", amount)
        def withdraw(self, amount):
            if amount>self.balance:
                print("Insufficient balance")
            else:
                self.balance-=amount
                print("Withdrawn:", amount)
        def get_balance(self):
            return self.balance
s=Account.SavingsAccount(1000)
while True:
    print("Banking System")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check BBalance")
    print("4. Exit")
    choice=int(input("Enter choice:"))
    if choice==1:
        amount=int(input("Enter amount:"))
        s.deposit(amount)
    elif choice==2:
        amount=int(input("Enter amount:"))
        s.withdraw(amount)
    elif choice==3:
        print("Get balance:",s.get_balance())
    elif choice==4:
        break
    else:
        print("INVALID CHOICE")
