class Category:
    def __init__(self, name: str):
        self.name = name
        self.ledger = []

    def deposit(self, amount: float, description = ""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount: float, description = ""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        else:
            return False

    def get_balance(self):
        balance: float = 0
        for item in self.ledger:
            balance += item["amount"]
        return balance

    def transfer(self, amount: float, category):

        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": f"Transfer to {category.name}"})

            category.ledger.append({"amount": amount, "description": f"Transfer from {self.name}"})

            return True
        else:
            return False

    def check_funds(self, amount: float):
        self.amount = amount
        if self.amount > self.get_balance():
            return False
        else:
            return True

    def __str__(self):
        return "\n".join([
            f"{str(self.name):*^30}",
            *(f'{item["description"]:23.23}{item["amount"]:>7.2f}' for item in self.ledger) ,
            (f'Total: {self.get_balance():.2f}')
        ])

def create_spend_chart(categories: list):
    withdrawals = []
    for category in categories:
        spent = sum(-item["amount"] for item in category.ledger if item["amount"] < 0)
        withdrawals.append(spent)

    total_spent = sum(withdrawals)

    percentages = [
        int((spent / total_spent) * 100 // 10) * 10 if total_spent > 0 else 0
        for spent in withdrawals
    ]

    chart = "Percentage spent by category\n"
    for level in range(100, -1, -10):
        chart += f"{level:>3}| "
        for p in percentages:
            chart += "o  " if p >= level else "   "
        chart += "\n"

    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    max_len = max(len(category.name) for category in categories)
    for i in range(max_len):
        chart += "     "
        for category in categories:
            char = category.name[i] if i < len(category.name) else " "
            chart += f"{char}  "
        if i < max_len - 1:
            chart += "\n"

    return chart
