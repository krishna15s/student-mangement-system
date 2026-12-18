
class ATM:
    def __init__(self, name, account_number, pin, balance):
        self.name = name
        self.account_number = account_number
        self.pin = pin
        self.balance = balance

    # Check PIN
    def verify_pin(self):
        entered_pin = input("Enter your ATM PIN: ")

        if entered_pin == self.pin:
            return True
        else:
            print("Invalid PIN!")
            return False

    # Check Balance
    def check_balance(self):
        if self.verify_pin():
            print("\nAvailable Balance:", self.balance)

    # Deposit Money
    def deposit(self):
        if self.verify_pin():
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                self.balance += amount
                print("Amount deposited successfully!")
                print("Updated Balance:", self.balance)
            else:
                print("Enter a valid amount!")

    # Withdraw Money
    def withdraw(self):
        if self.verify_pin():
            amount = float(input("Enter withdrawal amount: "))

            if amount <= 0:
                print("Enter a valid amount!")

            elif amount > self.balance:
                print("Insufficient Balance!")

            else:
                self.balance -= amount
                print("Please collect your cash.")
                print("Remaining Balance:", self.balance)

    # Change PIN
    def change_pin(self):
        if self.verify_pin():
            new_pin = input("Enter your new 4-digit PIN: ")

            if new_pin.isdigit() and len(new_pin) == 4:
                self.pin = new_pin
                print("PIN changed successfully!")
            else:
                print("PIN must contain exactly 4 digits.")

    # Account Details
    def account_details(self):
        if self.verify_pin():
            print("\n----- ACCOUNT DETAILS -----")
            print("Name:", self.name)
            print("Account Number:", self.account_number)
            print("Balance:", self.balance)


# Create ATM Object
atm = ATM("Krishna", "1234567890", "1234", 10000)

# ATM Menu
while True:

    print("\n========== ATM MANAGEMENT SYSTEM ==========")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Change PIN")
    print("5. Account Details")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        atm.check_balance()

    elif choice == "2":
        atm.deposit()

    elif choice == "3":
        atm.withdraw()

    elif choice == "4":
        atm.change_pin()

    elif choice == "5":
        atm.account_details()

    elif choice == "6":
        print("Thank you for using ATM!")
        break

    else:
        print("Invalid choice! Please try again.")
