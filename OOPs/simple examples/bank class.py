
''' create acccount class with two attr - balance and acc number 
create method for withdraw and deposit and printing balance'''

class account:
    
    def checkAccNo(self, accNo):
        
        if self.accNo != accNo:
            print("Wrong account number !!!")
            return False
        
        return True
    
    # constructor -->
    def __init__(self, accNo):
        self.balance = 0
        self.accNo = accNo
        
    # deposite money -->
    def deposit(self, money, accNo):
        
        if self.checkAccNo(accNo) == False:
            return
        
        self.balance += money
      
    # withdraw money -->  
    def withdraw(self, money, accNo):
        
        if self.checkAccNo(accNo) == False:
            return
        
        if money > self.balance :
            print("You Can not withdaw more than your balance !!!")
            return
        
        amount = money
        self.balance -= money
        
        print(f"Money withdral : {amount}")
        
        return amount
    
    # balance checking -->
    def checkBalance(self):
        print(f"Remaining balance is {self.balance}")
        
# object -->
person = account(12345)

person.deposit(1500, 12355)
person.deposit(1500, 12345) # 1500 deposited

person.checkBalance()

person.withdraw(1500, 12355)
person.withdraw(500, 12345)

person.checkBalance()

person.withdraw(1000, 12345)
person.checkBalance()

person.withdraw(100, 12345)



