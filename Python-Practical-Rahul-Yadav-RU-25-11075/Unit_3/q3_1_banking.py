# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 3
# Question: 3.1

"""Multi-Account Banking Application"""
from datetime import datetime


class BankAccount:
    total_accounts = 0       # class variable
    interest_rate = 4.0      # class variable (% per annum)
    OVERDRAFT_LIMIT = 0      # no overdraft: withdrawals cannot exceed balance

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not BankAccount.validate_account_number(account_number):
            raise ValueError("Account number must be exactly 8 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number   # protected
        self.holder = holder
        self.__balance = float(opening_balance)  # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # --- helpers ---
    def _log(self, kind, amount):
        self.history.append((datetime.now().strftime("%H:%M:%S"), kind, amount, self.__balance))

    @property
    def balance(self):
        return self.__balance

    @property
    def account_number(self):
        return self._account_number

    # --- operations ---
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance + self.OVERDRAFT_LIMIT:
            raise ValueError(f"Insufficient funds (balance {self.__balance:.2f}).")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = (self.history[-1][0], f"TRANSFER->{other.account_number}", amount, self.__balance)

    def show_history(self):
        print(f"{'Time':<10}{'Type':<24}{'Amount':>10}{'Balance':>12}")
        for t, k, a, b in self.history:
            print(f"{t:<10}{k:<24}{a:>10.2f}{b:>12.2f}")

    @classmethod
    def set_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = rate

    @staticmethod
    def validate_account_number(number):
        return isinstance(number, str) and number.isdigit() and len(number) == 8

    def __str__(self):
        return f"[{self._account_number}] {self.holder}: Rs. {self.__balance:.2f}"


def find(accounts, number):
    if number not in accounts:
        raise KeyError("Account not found.")
    return accounts[number]


def main():
    accounts = {}
    while True:
        print("\n1.Create  2.Deposit  3.Withdraw  4.Transfer  5.History  6.Set interest rate  7.List  0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("8-digit account number: ").strip()
                if num in accounts:
                    raise ValueError("Account already exists.")
                accounts[num] = BankAccount(num, input("Holder name: "), float(input("Opening balance: ")))
                print("Account created.")
            elif ch == "2":
                find(accounts, input("Account no: ")).deposit(float(input("Amount: ")))
                print("Deposited.")
            elif ch == "3":
                find(accounts, input("Account no: ")).withdraw(float(input("Amount: ")))
                print("Withdrawn.")
            elif ch == "4":
                src = find(accounts, input("From account: "))
                dst = find(accounts, input("To account: "))
                src.transfer(dst, float(input("Amount: ")))
                print("Transferred.")
            elif ch == "5":
                find(accounts, input("Account no: ")).show_history()
            elif ch == "6":
                BankAccount.set_interest_rate(float(input("New rate %: ")))
                print("Rate updated.")
            elif ch == "7":
                for a in accounts.values():
                    print(a)
                print(f"Total accounts: {BankAccount.total_accounts} | Interest rate: {BankAccount.interest_rate}%")
            elif ch == "0":
                break
            else:
                print("Invalid choice.")
        except (ValueError, KeyError) as e:
            print("Error:", e.args[0] if e.args else e)


if __name__ == "__main__":
    main()
