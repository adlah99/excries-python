from bankAccount import BankAccount

class InvestorAccount(BankAccount):
    def __init__(self,number,balance):
        super().__init__(number,balance)
        self.__invest_porfalio={}

    def get_invest_porfalio(self):
        return self.__invest_porfalio
    def add_investement(self,name_invest,amount):
        if 0<amount<= self._balance:
            self._balance-=amount
            if name_invest in self.__invest_porfalio:
                self.__invest_porfalio[name_invest]+=amount
            else:
                self.__invest_porfalio[name_invest]=amount
        else:
            print(f"Insufficient funds for {amount}$ investement in {name_invest}")

    def remove_investement(self,name_invest):
        if name_invest in self.__invest_porfalio:
            invest_amount=self.__invest_porfalio.pop(name_invest) 
            self._balance+=invest_amount
        else:
            print(f"Investement not found: {name_invest}")

invest_account = InvestorAccount("1054367",5000)
invest_account.add_investement("Real Estate",2000)
invest_account.add_investement("Stocks",1700)
print(f"Investement Porfolio: {invest_account.get_invest_porfalio()}")
# print(f"Balance: {invest_account.get_invest_porfalio()}")
print(f"Balance: {invest_account.get_balance()}")
