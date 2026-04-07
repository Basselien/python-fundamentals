

employees = [
    {"name": "Davis", "dept": "Sales", "salary": 50000},
    {"name": "Jasmine", "dept": "Tech", "salary": 90000},
    {"name": "Okobolo", "dept": "Sales", "salary": 75000},
    {"name": "Smith", "dept": "Tech", "salary": 85000},
    {"name": "Johnson", "dept": "Sales", "salary": 60000},
]
sorted_employees = sorted(employees, key = lambda x: (x["dept"], -x["salary"]))
print(sorted_employees)


data = [10, 20, 30, 40, 50]
first, *rest = data
*init, last = data 
a = "hello"
b = "world"
a,b = b,a
record = ("Davis", 42, "London")
_, important, _ = record

print(first, rest, init, last, a, b, important)

from functools import partial  

def format_value(value, prefix, decimals):
    return f"{prefix}{value:.{decimals}f}"

formatted_value = partial(format_value, prefix="$", decimals=2)
formatted_percentage = partial(format_value, prefix="", decimals=1)

print(formatted_value(100.5678))
print(formatted_percentage(0.5678)+"%")