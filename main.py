import json
from pathlib import Path

DATA_FILE = "accounts.json"


class BankingSystem:
    def __init__(self):
        self.accounts = []
        self.load_data()

    def load_data(self):
        try:
            if Path(DATA_FILE).exists():
                with open(DATA_FILE, "r") as file:
                    self.accounts = json.load(file)
            else:
                self.accounts = []
        except json.JSONDecodeError:
            print("Invalid JSON file.")
            self.accounts = []

    def save_data(self):
        with open(DATA_FILE, "w") as file:
            json.dump(self.accounts, file, indent=4)

    def create_account(self):
        try:
            account_no = int(input("Enter Account Number: "))

            if any(
                account["account_no"] == account_no
                for account in self.accounts
            ):
                print("Account already exists.")
                return

            name = input("Enter Customer Name: ").strip()
            initial_balance = float(
                input("Enter Initial Deposit: ")
            )

            if initial_balance < 0:
                print("Balance cannot be negative.")
                return

            account = {
                "account_no": account_no,
                "name": name,
                "balance": initial_balance,
                "transactions": [
                    f"Account created with ₹{initial_balance}"
                ]
            }

            self.accounts.append(account)

            self.save_data()

            print("Account created successfully.")

        except ValueError:
            print("Invalid input.")

    def view_accounts(self):
        if not self.accounts:
            print("No accounts found.")
            return

        print("\n" + "=" * 60)

        for account in self.accounts:
            print(f"Account No : {account['account_no']}")
            print(f"Name       : {account['name']}")
            print(f"Balance    : ₹{account['balance']:.2f}")
            print("-" * 60)

    def search_account(self):
        try:
            account_no = int(
                input("Enter Account Number: ")
            )

            account = self.find_account(account_no)

            if account:
                print("\nAccount Found")
                print("=" * 60)
                print(f"Account No : {account['account_no']}")
                print(f"Name       : {account['name']}")
                print(f"Balance    : ₹{account['balance']:.2f}")
            else:
                print("Account not found.")

        except ValueError:
            print("Invalid account number.")

    def deposit_money(self):
        try:
            account_no = int(
                input("Enter Account Number: ")
            )

            account = self.find_account(account_no)

            if not account:
                print("Account not found.")
                return

            amount = float(
                input("Enter Deposit Amount: ")
            )

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

            account["balance"] += amount

            account["transactions"].append(
                f"Deposited ₹{amount}"
            )

            self.save_data()

            print("Deposit successful.")

        except ValueError:
            print("Invalid amount.")

    def withdraw_money(self):
        try:
            account_no = int(
                input("Enter Account Number: ")
            )

            account = self.find_account(account_no)

            if not account:
                print("Account not found.")
                return

            amount = float(
                input("Enter Withdrawal Amount: ")
            )

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

            if amount > account["balance"]:
                print("Insufficient balance.")
                return

            account["balance"] -= amount

            account["transactions"].append(
                f"Withdrawn ₹{amount}"
            )

            self.save_data()

            print("Withdrawal successful.")

        except ValueError:
            print("Invalid amount.")

    def transfer_money(self):
        try:
            from_account_no = int(
                input("Sender Account Number: ")
            )

            to_account_no = int(
                input("Receiver Account Number: ")
            )

            amount = float(
                input("Transfer Amount: ")
            )

            sender = self.find_account(from_account_no)
            receiver = self.find_account(to_account_no)

            if not sender or not receiver:
                print("One or both accounts not found.")
                return

            if amount <= 0:
                print("Amount must be greater than zero.")
                return

            if sender["balance"] < amount:
                print("Insufficient balance.")
                return

            sender["balance"] -= amount
            receiver["balance"] += amount

            sender["transactions"].append(
                f"Transferred ₹{amount} to {to_account_no}"
            )

            receiver["transactions"].append(
                f"Received ₹{amount} from {from_account_no}"
            )

            self.save_data()

            print("Transfer successful.")

        except ValueError:
            print("Invalid input.")

    def transaction_history(self):
        try:
            account_no = int(
                input("Enter Account Number: ")
            )

            account = self.find_account(account_no)

            if not account:
                print("Account not found.")
                return

            print("\nTransaction History")
            print("=" * 60)

            for transaction in account["transactions"]:
                print(transaction)

        except ValueError:
            print("Invalid account number.")

    def delete_account(self):
        try:
            account_no = int(
                input("Enter Account Number: ")
            )

            account = self.find_account(account_no)

            if not account:
                print("Account not found.")
                return

            self.accounts.remove(account)

            self.save_data()

            print("Account deleted successfully.")

        except ValueError:
            print("Invalid account number.")

    def bank_statistics(self):
        total_accounts = len(self.accounts)

        total_balance = sum(
            account["balance"]
            for account in self.accounts
        )

        print("\nBank Statistics")
        print("=" * 40)
        print(f"Total Accounts : {total_accounts}")
        print(f"Total Balance  : ₹{total_balance:.2f}")

    def find_account(self, account_no):
        for account in self.accounts:
            if account["account_no"] == account_no:
                return account
        return None

    def menu(self):
        while True:

            print("\n")
            print("=" * 60)
            print("BANKING SYSTEM")
            print("=" * 60)

            print("1. Create Account")
            print("2. View Accounts")
            print("3. Search Account")
            print("4. Deposit Money")
            print("5. Withdraw Money")
            print("6. Transfer Money")
            print("7. Transaction History")
            print("8. Delete Account")
            print("9. Bank Statistics")
            print("10. Exit")

            choice = input("Enter Choice: ")

            if choice == "1":
                self.create_account()

            elif choice == "2":
                self.view_accounts()

            elif choice == "3":
                self.search_account()

            elif choice == "4":
                self.deposit_money()

            elif choice == "5":
                self.withdraw_money()

            elif choice == "6":
                self.transfer_money()

            elif choice == "7":
                self.transaction_history()

            elif choice == "8":
                self.delete_account()

            elif choice == "9":
                self.bank_statistics()

            elif choice == "10":
                print("Thank you for using Banking System.")
                break

            else:
                print("Invalid choice.")


if __name__ == "__main__":
    app = BankingSystem()
    app.menu()