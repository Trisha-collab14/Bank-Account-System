class BankAccount:
    defaultAccNumber = 1

    def __init__(self, name, balance=1000):
        defaultAccNumber = 1

        self.name = name
        self.balance = balance
        # Each new account should automatically receive the next account number
        self.account_number = BankAccount.defaultAccNumber
        BankAccount.defaultAccNumber += 1
        
        print(f"Account created for {self.name} with account number {self.account_number} and INITIAL balance {self.balance}")



        
    def deposit(self, amount):
        if amount>0:
            self.balance += amount
            print(f"Deposited {amount}. New balance is {self.balance}")
        else:
            print("Deposit amount must be positive")
            
            
            
    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient amount. Withdrawal failed.")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance is {self.balance}")
    
    
    def getBalance(self):
        print(f"Current balance is {self.balance}")
        return self.balance
    
    # Account created for Omkar
    # Initial balance: 1000
    #
    # Deposit 1000
    # Balance: 2000
    #Withdraw 500
    # Balance: 1500

# Create a bank account for Omkar

account1 = BankAccount("Omkar")
# Deposit 1000
account1.deposit(1000)
# Withdraw 500
account1.withdraw(500)
# Get current balance   
account1.getBalance()

        
            
