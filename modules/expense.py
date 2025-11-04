class Expense:
    def __init__(self, amount, category, date):
        self.amount = float(amount)
        self.category = category
        self.date = date

    def __str__(self):
        return f"{self.amount},{self.category},{self.date}"