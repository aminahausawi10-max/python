#BANK OBJECT ORIENTED PROGRAM

class bank:
    def __init__(self,cust,name,bal):
        self.cust_name=self.cust_names
        sel.bal=bal

    def withdraw(self,amount):
        self.amount=amount
        self.bal += self.amount
        print("-" * 10)
        print("YOUR BAL:: ",self.bal)

    def transfer(self,amount):
            self.amount=amount
            self.bal -= self.amount


    def showbal(self):
                print("YOUR MEW BAL:: ",self.bal)

                


bank1=bank("ali",80000)
bank2=bank("samra",10000)
print(bank2.cust_name)
bank1.deposite(80000)
bank1.withdraw(1000)
bank1.showbal()