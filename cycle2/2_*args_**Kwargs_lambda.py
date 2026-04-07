def display_profile(**kwargs):
    if len(kwargs) == 0:
        print("No profile data provided")
    else:
        for key,value in kwargs.items():
         print(f"{key} {value}")
display_profile(name = "Davis",
        age = 25,
        city = "London"
)

numbers = [5, 2, 8, 1, 9, 3]
students = [
    {"name": "Davis", "score": 85}, 
    {"name": "Jasmine", "score": 92}, 
    {"name": "Okobolo", "score": 78}
]
sorted_numbers = sorted(numbers, reverse = True)
sorted_students = sorted(students, key = lambda s: s["score"], reverse = True)

print(sorted_numbers)
print(sorted_students)




def summarise_orders(**kwargs):
    if len(kwargs) == 0:
        return ("no order placed")
    total = 0
    for key, value in kwargs.items():
        total = total + value
    count = len(kwargs)
    return f"Items: {count} | Total: £{total:.2f}"
print(summarise_orders(burger=5.99, fries=2.49, drink=1.99))

def add_all(*args):
    total = 0 
    for arg in args:
        total = total + arg
    return total 
print(add_all(1, 2, 3, 4, 5))
print(add_all(10, 20))
print(add_all(7))

def summarise_scores(subject, *args):
    if len(args) == 0:
        return ("No grades")
    total = sum(args)
    count = len(args)
    average = total / count 
    highest = max(args)
    lowest = min(args)
    return f"{subject} | Score: {count} | Average: {average:.1f} | Highest: {highest} | Lowest: {lowest}"

print(summarise_scores("Math", 92, 78, 65, 88, 70))
print(summarise_scores("Science", 95, 100, 82))


def create_profile(**kwargs):
    if len(kwargs) == 0:
        return ("No profile")
    result = ""
    for key, value in kwargs.items():
        result = result + f"{key}: {value} | "
    return result
print(create_profile(name="Davis", age=25, city="London"))
print(create_profile(name="Jasmine", job="Developer", country="UK", age=30))
print(create_profile())

def calculate_order(**kwargs):
    if len(kwargs) == 0:
        return "No order was placed"
    total = 0 
    for key, value in kwargs.items():
        total = total + value
        count = len(kwargs)
    return f"Items: {count} | Total: ${total:.2f}"
print(calculate_order(burger=5.99, fries=2.49, drink=1.99))
    
def build_report(title, **kwargs):
    report = f"=== {title} ===\n"    
    for key, value in kwargs.items():
        report = report + f"{key}: {value:.2f}\n"      
    report = report + "===================="          
    return report
print(build_report("Sales Report", total_sales=1500.00, new_customers=25, returns=3))

    

    







