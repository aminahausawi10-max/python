#bankinf system

class Zenith:
    def __init__(self,bal):
        self.name= str(input("ENTRER YOUR NAME"))
        self.bal=bal

    def deposite(self):
        self.amount=float(input("ENTER DEPOSIT ACCOUNT: "))
        self.bal += self.amount
        print("DEPOSTIED SUCCESFULLY")
        print("-" * 10)
        print("CURRENT BAL:: ",self.bal)
     
    def  withdraw(self):
        self.amount=float(input("ENTER WITHDRAW AMOUNT:"))
        self.bal -= self.amount
        print("WITHDRAW SUCCESFULLY")
        print("-" * 10)
        print("CURRENT BAL:: ",self.bal)

    def showbal(self):
                print("YOUR MEW BAL:: ",self.bal)

    def acc(self):
        while True:
            print("1. Withdraw")
            print("2. Deposit")
            print("3. Showbal")
            print("4. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.withdraw()
            elif choice == "2":
                self.deposite()
            elif choice == "3":
                self.showbal()
            elif choice == "4":
                print("Thank you for banking with us.")
                break
            else:
                print("Invalid option. Try again.")

bank1=Zenith(80000)
bank1.acc()