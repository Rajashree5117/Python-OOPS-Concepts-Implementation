'''create an account class with 2 attributes - balance and account number, create methods for debit,credit and printing with the balance'''

class Account:
    def __init__(self,bal,acc):
        '''self.any variable_name=parameters passed in constructor or method eg: self.balance=bal'''
        self.balance=bal
        self.account=acc
    def debit(self,amount):
        self.balance=self.balance-amount
        print("total amount=",self.get_balance())
        return self.balance
    def credit(self,amount):
        self.balance=self.balance+amount
        return self.balance
    def get_balance(self):
        return self.balance

'''object creation syntax variable_name=Class(pass parameters according to the method that we would like to apply for this object)'''
customer=Account(10000000,9999999)
print(customer.debit(1000))
print(customer.credit(5000))
print(customer.credit(50000))


'''syntax print(object.variablename(samevariablename that we used in method(which we want to invoke)))'''
print(customer.balance)
print(customer.account)


