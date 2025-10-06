import pickle
import os

class Account:
    def __init__(self, acno=0, name="", acc_type="S", deposit=0):
        self.acno = acno
        self.name = name
        self.type = acc_type.upper()
        self.deposit = deposit

    def create_account(self):
        self.acno = int(input("Enter The account No. (8 digits): "))
        if len(str(self.acno)) != 8:
            print("Invalid account number format. Please enter an 8-digit account number.")
            return False
        self.name = input("Enter The Name of The account Holder: ")
        self.type = input("Enter Type of The account (C/S): ").upper()
        self.deposit = int(input("Enter The Initial amount (>=25000 for Saving and >=50000 for Current): "))
        print("\nAccount Created Successfully...\n")
        return True

    def show_account(self):
        print(f"Account No. : {self.acno}")
        print(f"Account Holder Name : {self.name}")
        print(f"Type of Account : {self.type}")
        print(f"Balance amount : {self.deposit}")

    def modify(self):
        print(f"Account No. : {self.acno}")
        self.name = input("Modify Account Holder Name : ")
        self.type = input("Modify Type of Account : ").upper()
        self.deposit = int(input("Modify Balance amount : "))

    def dep(self, amount):
        self.deposit += amount

    def draw(self, amount):
        self.deposit -= amount

    def report(self):
        print(f"{self.acno:<10}{self.name:<15}{self.type:<6}{self.deposit:<10}")

    def retacno(self):
        return self.acno

    def retdeposit(self):
        return self.deposit

    def rettype(self):
        return self.type


FILENAME = "account.dat"

def save_account(account):
    with open(FILENAME, "ab") as file:
        pickle.dump(account, file)

def load_accounts():
    accounts = []
    if os.path.exists(FILENAME):
        with open(FILENAME, "rb") as file:
            while True:
                try:
                    accounts.append(pickle.load(file))
                except EOFError:
                    break
    return accounts

def overwrite_accounts(accounts):
    with open(FILENAME, "wb") as file:
        for ac in accounts:
            pickle.dump(ac, file)

def display_all():
    accounts = load_accounts()
    print("\nACCOUNT HOLDER LIST\n")
    print("A/c No.   Name            Type   Balance")
    print("=" * 40)
    for ac in accounts:
        ac.report()

def display_sp(acno):
    accounts = load_accounts()
    found = False
    for ac in accounts:
        if ac.retacno() == acno:
            ac.show_account()
            found = True
            break
    if not found:
        print("Account not found!")

def delete_account(acno):
    accounts = load_accounts()
    accounts = [ac for ac in accounts if ac.retacno() != acno]
    overwrite_accounts(accounts)
    print("Account Deleted Successfully")

def modify_account(acno):
    accounts = load_accounts()
    found = False
    for ac in accounts:
        if ac.retacno() == acno:
            ac.show_account()
            print("Enter New Details:")
            ac.modify()
            found = True
            break
    if found:
        overwrite_accounts(accounts)
        print("Record Updated")
    else:
        print("Account not found!")

def deposit_withdraw(acno, option):
    accounts = load_accounts()
    found = False
    for ac in accounts:
        if ac.retacno() == acno:
            ac.show_account()
            if option == 1:
                amt = int(input("Enter The amount to be Deposited: "))
                ac.dep(amt)
            elif option == 2:
                amt = int(input("Enter The amount to be Withdrawn: "))
                if (ac.retdeposit() - amt < 25000 and ac.rettype() == 'S') or \
                   (ac.retdeposit() - amt < 50000 and ac.rettype() == 'C'):
                    print("Insufficient balance")
                else:
                    ac.draw(amt)
            found = True
            break
    if found:
        overwrite_accounts(accounts)
        print("Transaction Successful")
    else:
        print("Account not found!")


def intro():
    print("\n\n\tBANK MANAGEMENT SYSTEM")
    print("\tMade by: Meet Pala\n")


def main():
    intro()
    while True:
        print("\nMAIN MENU")
        print("1. NEW ACCOUNT")
        print("2. DEPOSIT AMOUNT")
        print("3. WITHDRAW AMOUNT")
        print("4. BALANCE ENQUIRY")
        print("5. ALL ACCOUNT HOLDER LIST")
        print("6. CLOSE AN ACCOUNT")
        print("7. MODIFY AN ACCOUNT")
        print("8. EXIT")

        choice = input("Select Your Option (1-8): ")

        if choice == '1':
            ac = Account()
            if ac.create_account():
                save_account(ac)
        elif choice == '2':
            num = int(input("Enter The account No.: "))
            deposit_withdraw(num, 1)
        elif choice == '3':
            num = int(input("Enter The account No.: "))
            deposit_withdraw(num, 2)
        elif choice == '4':
            num = int(input("Enter The account No.: "))
            display_sp(num)
        elif choice == '5':
            display_all()
        elif choice == '6':
            num = int(input("Enter The account No.: "))
            delete_account(num)
        elif choice == '7':
            num = int(input("Enter The account No.: "))
            modify_account(num)
        elif choice == '8':
            print("Thanks for using Bank Management System")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()