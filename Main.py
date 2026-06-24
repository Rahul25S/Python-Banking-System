from datetime import datetime


class Account:
    def __init__(self, acc_no, name, pin, balance=0):
        self.acc_no = acc_no
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []

    def add_transaction(self, message):
        time = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        self.transactions.append(f"{time} - {message}")


accounts = []


def find_account(acc_no):
    for acc in accounts:
        if acc.acc_no == acc_no:
            return acc
    return None


def create_account():
    acc_no = input("Enter Account Number: ")

    if find_account(acc_no):
        print("Account already exists!")
        return

    name = input("Enter Name: ")
    pin = input("Set 4-digit PIN: ")

    account = Account(acc_no, name, pin)
    account.add_transaction("Account Created")

    accounts.append(account)

    print("Account created successfully!")


def login():
    acc_no = input("Enter Account Number: ")
    pin = input("Enter PIN: ")

    account = find_account(acc_no)

    if account and account.pin == pin:
        print(f"\nWelcome {account.name}")
        account_menu(account)
    else:
        print("Invalid Account Number or PIN!")


def deposit(account):
    try:
        amount = float(input("Enter Amount: "))

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        account.balance += amount
        account.add_transaction(f"Deposited ₹{amount}")

        print("Deposit Successful!")

    except ValueError as e:
        print(e)


def withdraw(account):
    try:
        amount = float(input("Enter Amount: "))

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if amount > account.balance:
            raise Exception("Insufficient Balance.")

        account.balance -= amount
        account.add_transaction(f"Withdrawn ₹{amount}")

        print("Withdrawal Successful!")

    except Exception as e:
        print(e)


def check_balance(account):
    print(f"Current Balance: ₹{account.balance}")


def transfer(account):
    receiver_acc_no = input("Enter Receiver Account Number: ")

    receiver = find_account(receiver_acc_no)

    if not receiver:
        print("Receiver Account Not Found!")
        return

    try:
        amount = float(input("Enter Amount to Transfer: "))

        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")

        if amount > account.balance:
            raise Exception("Insufficient Balance.")

        account.balance -= amount
        receiver.balance += amount

        account.add_transaction(
            f"Transferred ₹{amount} to {receiver.acc_no}"
        )

        receiver.add_transaction(
            f"Received ₹{amount} from {account.acc_no}"
        )

        print("Transfer Successful!")

    except Exception as e:
        print(e)


def transaction_history(account):
    print("\n----- Transaction History -----")

    if len(account.transactions) == 0:
        print("No Transactions Found")
    else:
        for t in account.transactions:
            print(t)


def account_menu(account):
    while True:
        print("\n===== ACCOUNT MENU =====")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Balance Inquiry")
        print("4. Fund Transfer")
        print("5. Transaction History")
        print("6. Logout")

        choice = input("Enter Choice: ")

        if choice == "1":
            deposit(account)

        elif choice == "2":
            withdraw(account)

        elif choice == "3":
            check_balance(account)

        elif choice == "4":
            transfer(account)

        elif choice == "5":
            transaction_history(account)

        elif choice == "6":
            print("Logged Out Successfully!")
            break

        else:
            print("Invalid Choice!")


while True:
    print("\n===== PYTHON BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        login()

    elif choice == "3":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")