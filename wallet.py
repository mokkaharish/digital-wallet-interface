
class DigitalWallet:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        self.transactions = []

    def check_balance(self):
        print("\nCurrent Balance: ₹", self.balance)

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited ₹{amount}")
            print("Deposit successful!")
        else:
            print("Enter a valid amount.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a valid amount.")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn ₹{amount}")
            print("Withdrawal successful!")

    def show_transactions(self):
        print("\nTransaction History:")
        if not self.transactions:
            print("No transactions yet.")
        else:
            for transaction in self.transactions:
                print("-", transaction)


print("================================")
print("       DIGITAL WALLET")
print("================================")

name = input("Enter wallet owner's name: ")
wallet = DigitalWallet(name)

while True:
    print("\n1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transaction History")
    print("5. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        wallet.check_balance()

    elif choice == "2":
        amount = float(input("Enter deposit amount: ₹"))
        wallet.deposit(amount)

    elif choice == "3":
        amount = float(input("Enter withdrawal amount: ₹"))
        wallet.withdraw(amount)

    elif choice == "4":
        wallet.show_transactions()

    elif choice == "5":
        print("Thank you for using Digital Wallet!")
        break

    else:
        print("Invalid choice. Try again.")
      
