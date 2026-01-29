class InsufficientBalance(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"can not withdraw {amount}. Available balance is {balance}.")

def withdraw(balance, amount):
    if balance < amount:
        raise InsufficientBalance(balance, amount)
    return balance - amount

#Handline exceptions
try:
    new_balance = withdraw(5000,10000)
except InsufficientBalance as e:
    print(f"Transaction failed: {e}")
else:
    print("New balance is ", new_balance)
finally:
    print("Transaction completed!")

