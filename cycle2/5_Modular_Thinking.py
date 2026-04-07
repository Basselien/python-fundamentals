raw_expenses = [
    "2024-03-15, Food, 45.50, Lunch meeting",
    "2024-03-16, Transport, 12.00, Uber",
    "2024-03-17, Food, 8.99, Coffee and snacks",
    "2024-03-18, Entertainment, 55.00, Concert tickets",
    "2024-03-19, Transport, 25.50, Train fare",
    "2024-03-20, Food, abc, Bad data here",
    "2024-03-21, Entertainment, 120.00, Dinner out",
]

def parse_expense(raw: str) -> dict:
    parts = raw.split(",")
    try:
        amount = float(parts[2].strip())
    except ValueError:
        return None
        
    return {
        "date": parts[0].strip(),
        "category": parts[1].strip(),
        "amount": amount,
        "description": parts[3].strip()
    }

print(parse_expense("2024-03-15, Food, 45.50, Lunch meeting"))
print(parse_expense("2024-03-20, Food, abc, Bad data here"))


def validate_expense(expense:dict) -> bool:
    if expense is not None and expense["amount"] > 0:
        return True
    else:
        return False
print(validate_expense({"date": "2024-03-15", "category": "Food", "amount": 45.50, "description": "Lunch"}))
print(validate_expense(None))
print(validate_expense({"date": "2024-03-15", "category": "Food", "amount": -5, "description": "Lunch"}))

def calculate_totals(expenses: list) -> dict:
    if len(expenses) == 0:
        return ("No expenses")
    else:
        totals = {}
        for expense in expenses:
            category = expense["category"]
            if category not in totals:
                totals[category] = 0
            totals[category] = totals[category] + expense["amount"]
    return totals

expenses = [
    {"date": "2024-03-15", "category": "Food", "amount": 45.50, "description": "Lunch"},
    {"date": "2024-03-16", "category": "Transport", "amount": 12.00, "description": "Uber"},
    {"date": "2024-03-17", "category": "Food", "amount": 8.99, "description": "Coffee"},
]
print(calculate_totals(expenses))


def format_report(totals: dict, expenses: list) -> str:
    report = "--- Expense Report ---\n"
    for key, value in totals.items():
        report = report + f"{key}: £{value:.2f}\n"
    grand_total = sum(totals.values())
    report = report + f"----------------------\n"
    report = report + f"Total: £{grand_total:.2f}"
    return report
print(format_report({"Food": 54.49, "Transport": 12.0, "Entertainment": 175.00}, []))


def run_report(raw_expenses: list) -> None:
    valid_expenses = []                      
    for raw in raw_expenses:                 
        expense = parse_expense(raw)         
        if validate_expense(expense):        
            valid_expenses.append(expense)   
    totals = calculate_totals(valid_expenses) 
    print(format_report(totals, valid_expenses)) 

run_report(raw_expenses)   


