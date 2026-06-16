class zenith:
    def __init__(self,bal):
        self.name=str(input("Enter name"))
        self.bal=bal

def  withdraw(self):
    self.amount=float(input("ENTER WITHDRAW AMOUNT"))
    self.bal -= self.amount
    print("WITHDRAW SUCCESFULLY")
    print("-" * 10)
    print("CURRENT BAL:: ",self.bal)

bank1=zenith(10000)
print(bank1.name)
bank1.withdraw()