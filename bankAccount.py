class BankAccount:
    
    def __init__(self, number, balance):
        self.__number=number
        self._balance=balance

    def get_number (self):#6getter
        return self.__number

    def set_number(self,new_number):#setter
        if len(new_number)==8 and new_number.isdigit()== True :# ترجع true 
            self.__number=new_number
        else:
            print("Invalid account number")

    def get_balance(self):
        return self._balance
    
    def deposit(self,amount):
        if amount>0 :
            self._balance += amount
            print(f"deposit {amount}$. New Balance: {self._balance}$")
        else:
            print("Invalid deposit amount")
    def withdraw(self,amount):
        if 0<amount<self._balance:
            self._balance-=amount
            print(f"withdrew {amount}$ . New Balance:{self._balance}$")
        else:
            print("Insufficient funds")



# account= BankAccount("47103520", 1000)
# account.set_number("27884790")
# print(f"Account number: {account.get_number()}")
# account.deposit(500)
# account.withdraw(3000)
# print(f"Balance: {account.get_balance()}$")