import json
from expense_models import Expense, InvalidExpenseError  

class ExpenseTracker:
    def __init__(self, filepath: str = "expenses.json"):
        self.filepath = filepath 
        self.expenses: list[Expense] =[]
        self.load_from_file()

    def add_expense(self, title: str,amount: float, category: str)-> Expense:
        clean_title = title.strip()
        clean_cat = category.strip().lower()

        if clean_title == "":
            raise InvalidExpenseError("Title cannot be empty!")
        if amount <= 0:
            raise InvalidExpenseError("Amount must be greater than Zero!")
        if clean_cat == "":
            clean_cat = "general"
        new_expense = Expense(title = clean_title, amount = float(amount),category = clean_cat )
        self.expenses.append(new_expense)
        self.save_to_file()
        return new_expense

    def get_total(self)->float:
        total = 0
        for i in self.expenses:
            total += i.amount
        return total

    def get_category_breakdown(self)->dict[str,float]:
        totals: dict[str,float] = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return totals

    def save_to_file(self) -> None:
        data = [e.to_dict()  for e in self.expenses ]
        with open(self.filepath, "w") as f:
            json.dump(data, f, indent = 2)

    def load_from_file(self)-> None:
        try:
            with open(self.filepath, "r") as f:
                raw_list = json.load(f)
                self.expenses = [
                    Expense( d["title"], d["amount"], d["category"] )
                    for d in raw_list
                ]
        except (FileNotFoundError, ValueError):
            self.expenses = []

            