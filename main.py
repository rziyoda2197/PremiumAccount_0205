class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        self.balance -= amount


class PremiumAccount(Account):
    def withdraw(self, amount):
        super().withdraw(amount)
        self.balance -= 1000  # xizmat haqqi


acc = PremiumAccount(1_000_000)
acc.withdraw(100_000)
print(acc.balance)
