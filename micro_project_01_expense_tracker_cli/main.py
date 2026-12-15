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
    print("Actual total:", t.get_total())
    assert t.get_total() == 450.0
    print("category breakdown:", t.get_category_breakdown())
    assert t.get_category_breakdown() == {"food": 300.0, "travel": 150.0}

    t2 = ExpenseTracker("test_expenses.json")
    assert t2.get_total() == 450.0

    try:
        t.add_expense("Bad", -50, "Food")
        assert False
    except InvalidExpenseError:
        pass

    os.remove("test_expenses.json")
    print("All tests passed!")

run_tests()



