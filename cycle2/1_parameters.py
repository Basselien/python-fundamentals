def multiply(a:int,b:int)-> int:
    """Returns the multiplication of 2 numbers """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        return "Error: both inputs should be numbers"
    else:
        return a * b
print(multiply(5, 3))

def greet(name:str, greeting:str="Hello")-> str:
    """Returns a greeting with the other persons name """
    if name is None:
        return("please provide a name")
    return f"{greeting}, {name}!"
print(greet("Alice"))

def min_max(numbers: list) -> tuple:
    """Returns the lowest and highest number from a list."""
    if len(numbers) == 0:
        return None, None
    lowest = min(numbers)
    highest = max(numbers)
    return lowest, highest

lowest, highest = min_max([5, 3, 9, 1, 7])
print(lowest, highest)

def add_all(*args):
    if len(args) == 0:
        return 0
    else:
        total = 0
        for num in args:
            total = total + num
        return total
print(add_all(1,2,3)) 
print(add_all(10,20,30))
print(add_all())

def summarise(*args):
    if len(args) == 0:
        return "no number provided"
    else:
        total = 0 
        for num in args:
            total = total + num 
        count = len(args)
        average = total / count
    return(f"Total:{total},| Count: {count},| Average: {average}")
print(summarise(1, 2, 3))

def collect_passing_scores(scores):
    passing = []
    for score in scores:
        if score > 50:
            passing.append(score)
    return passing
print(collect_passing_scores([45, 78, 23, 91, 50, 63, 12, 88]))
    
users = [
    {"name": "Davis", "age": 25, "active": True},
    {"name": "Jasmine", "age": 15, "active": True},
    {"name": "Okobolo", "age": 30, "active": False},
    {"name": "Smith", "age": 22, "active": True},
    {"name": "Johnson", "age": 12, "active": False},
]

def collect_valid_users(users):
    valid_user = []
    for user in users:
        if user["age"] >= 18 and user["active"] == True:
            valid_user.append(user)
    return valid_user
print(collect_valid_users(users))


        





    
    
