# Name: Priyanshu Mishra | ERP: 11048 | Unit: 3 | Question: 3.1
class BankAccount:
    total_accounts = 0
    interest_rate = 4.0

    def __init__(self, name, account_no, balance=0):
        self.name = name
        self._account_no = account_no
        self.__balance = balance
        self.history = []
        BankAccount.total_accounts += 1

    @staticmethod
    def valid_account(number):
        return number.isdigit() and len(number) >= 6

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit successful")
        else:
            print("Amount must be positive")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal successful")
        else:
            print("Insufficient balance or invalid amount")

    def transfer(self, other, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount
            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))
            print("Transfer successful")
        else:
            print("Transfer failed")

    @classmethod
    def update_rate(cls, rate):
        cls.interest_rate = rate

    def show(self):
        print(self.name, self._account_no, "Balance:", self.__balance)
        print("History:", self.history)

accounts = {}
while True:
    print("\n1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Show 6.Update interest 7.Exit")
    ch = input("Choice: ")
    if ch == "1":
        name = input("Name: ")
        number = input("Account number (min 6 digits): ")
        if BankAccount.valid_account(number) and number not in accounts:
            accounts[number] = BankAccount(name, number, float(input("Opening balance: ")))
            print("Account created")
        else:
            print("Invalid or duplicate account number")
    elif ch in ("2", "3", "5"):
        number = input("Account number: ")
        if number not in accounts:
            print("Account not found")
            continue
        if ch == "2": accounts[number].deposit(float(input("Amount: ")))
        elif ch == "3": accounts[number].withdraw(float(input("Amount: ")))
        else: accounts[number].show()
    elif ch == "4":
        a, b = input("From account: "), input("To account: ")
        if a in accounts and b in accounts:
            accounts[a].transfer(accounts[b], float(input("Amount: ")))
        else: print("Account not found")
    elif ch == "6":
        BankAccount.update_rate(float(input("New interest rate: ")))
        print("Updated rate:", BankAccount.interest_rate)
    elif ch == "7":
        print("Total accounts:", BankAccount.total_accounts)
        break
    else: print("Invalid choice")
