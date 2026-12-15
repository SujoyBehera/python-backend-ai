import os 
from expense_models import InvalidExpenseError
from tracker import ExpenseTracker

def run_tests()->None:
    if os.path.exists("test_expenses.json"):
        os.remove("test_expenses.json")

    t = ExpenseTracker("test_expenses.json")
    t.add_expense("        Swiggy", 250.0, "     Food")
    t.add_expense("        Auto", 150.0, "  Travel")
    t.add_expense("        Coffee", 50.0, "      Food   ")
    assert t.get_total() == 450.0
    assert t.get_category_breakdown() == {"food": 300.0, "travel": 150.0}
    t2 = ExpenseTracker("test_expenses.json")
    assert t2.get_total() == 450.0

    try:
        t.add_expense("Bad", -50, "Food")
        assert False
    except InvalidExpenseError:
        pass

    os.remove("test_expenses.json")

def run_cli() -> None:
    tracker = ExpenseTracker()

    while True:
        print("\n=== 💰 EXPENSE TRACKER CLI ===")
        print("1. Add Expense | 2. View All | 3. Summary | 4. Exit")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            title = input("Title: ")
            raw_amt = input("Amount (₹): ").strip()
            cat = input("Category: ")
            try:
                exp = tracker.add_expense(title, float(raw_amt), cat)
                print(f"✅ Added: {exp.title} (₹{exp.amount}) [{exp.category}]")
            except ValueError as err:
                print(f"❌ Error: {err}")

        elif choice == "2":
            if not tracker.expenses:
                print("📭 No expenses yet.")
            for idx, e in enumerate(tracker.expenses, start=1):
                print(f"  {idx}. {e.title} — ₹{e.amount} [{e.category}]")

        elif choice == "3":
            print(f"💵 Total: ₹{tracker.get_total()}")
            for cat, amt in tracker.get_category_breakdown().items():
                print(f"  • {cat}: ₹{amt}")

        elif choice == "4":
            print("👋 Bye!")
            break
        else:
            print("❌ Pick 1, 2, 3, or 4.")


if __name__ == "__main__":
    run_tests()
    run_cli()

