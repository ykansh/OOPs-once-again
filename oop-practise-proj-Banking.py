class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def generate_statement(self):
        print(f"Account Owner: {self.owner}")
        print(f"Current Balance: ₹{self.balance}")


class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        # 1. Reuse the parent's constructor to set owner and balance
        super().__init__(owner, balance)
        # Add the new property specific to SavingsAccount
        self.interest_rate = interest_rate

    def generate_statement(self):
        # 2. Reuse the parent's method to print basic details first
        super().generate_statement()
        # Add the extra savings-specific calculation
        interest = self.balance * (self.interest_rate / 100)
        print(f"Annual Interest Earned ({self.interest_rate}%): ₹{interest}")


# Usage
my_savings = SavingsAccount("Aarav", 10000, 4)
my_savings.generate_statement()

#This was copy pasted not done by me.