class BankAccount:
    def __init__(self, accountHolder, balance):
        self.accountHolder = accountHolder
        self.balance = balance

    def deposit(self, amount):
        self.balance = amount + self.balance
        return self.balance

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance = self.balance - amount
            return self.balance
        else:
            return "Insufficiant funds"

    @classmethod
    def create_account_with_initial_balance(cls, name, balance):
        return cls(name, balance)

    @staticmethod
    def calculate_interest(balance, rate):
        interest = (int(balance) * int(rate))/100
        return interest


user1 = BankAccount.create_account_with_initial_balance("Eakempreet", 1000)
print(f'Account Holder: {user1.accountHolder}')
print(f'Initial Balance: {user1.balance}')

print("Depositing 500...")
desposting = user1.deposit(500)
print("New Balance:", desposting)

print("Withdrawing 200...")
withdrawal = user1.withdraw(200)
print("New Balance:", withdrawal)

interest = BankAccount.calculate_interest(withdrawal, 5)
print(f'Interest on Balance (5%): {interest}')
