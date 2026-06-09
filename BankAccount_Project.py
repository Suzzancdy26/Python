class BankAccount():
 def __init__(self, account_holder_name, account_balance):
  self.account_holder_name = account_holder_name
  self.account_balance = account_balance

 def display(self):
   print(f"Account holder name: {self.account_holder_name}\n Account balance: {self.account_balance}")


Name = input("Enter the name of the account holder: ")
account_balance = 15000

acc = BankAccount(Name, account_balance)
acc.display()

print(f"{account_balance} is the total amount in the user's account\n")

while True:
   ask = int(input("Do you want to add deposits?\nIf yes enter 1, if no enter 2: "))

   if ask == 1:
     money = float(input("Add the deposit: "))
     account_balance = account_balance + money
     print(f"This account credited with {money} amount. The current balance is {account_balance}")

   else:
     break


while True:
  ask1 = int(input("Do you want to withdraw deposits?\nIf yes enter 1, if no enter 2: "))

  if ask1 == 1:
    money = float(input("Withdraw the deposit: "))
    account_balance = account_balance - money
    print(f"This account debited with {money} amount. The current balance is {account_balance}")

  else:
    break