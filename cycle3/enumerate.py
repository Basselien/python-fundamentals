def print_numbered_list(items):
    for i, item in enumerate(items,1):
       print(f"{i}. {item}")  
(print_numbered_list(['Burger','Fries','Drink']))


def find_position(items,target):
    for i, item in enumerate(items,1):
        if item == target:
            return i
    return "Not Found"
print(find_position(["Burger", "Fries", "Drink"], "Fries"))
print(find_position(["Burger", "Fries", "Drink"], "Pizza"))

def pair_students(students, grades):
    pairs = []
    for student, grade in zip(students,grades):
       pairs.append({"student": student, "grade": grade})
    return pairs
print(pair_students(["Davis", "Jasmine"], [85, 92]))
    
def find_top_student(students, scores):
    smartest = ""
    high_score = 0
    for student, score in zip(students,scores):
        if score > high_score:
            high_score = score
            smartest = student
    return f"top student: {smartest} with {high_score}"
print(find_top_student(["Davis", "Jasmine", "Okobolo", "Smith", "Johnson"], [85, 92, 78, 55, 90]))

def print_menu(items, prices):
    for i, (item,price) in enumerate(zip(items,prices),1):
        print(f"{i}.{item} - ${price:.2f}")
print_menu(["Burger", "Fries", "Drink"], [5.99, 2.49, 1.99])

def find_cheapest(items, prices):
    name = ""
    cheap = float("inf")
    for i, (item, price) in enumerate(zip(items,prices),1):
        if price < cheap:
            cheap = price
            name = item
    return f"{i}. {name} {cheap:.2f}"
print(find_cheapest(["Burger", "Fries", "Drink"], [5.99, 2.49, 1.99]))    

def compare_teams(team_a, team_b):
    total_a = 0
    total_b = 0
    for i, (score_a, score_b) in enumerate(zip(team_a,team_b),1):
        total_a = total_a + score_a
        total_b = total_b + score_b
        if score_a > score_b:
           print(f"Round: {i} {score_a} VS {score_b} → Team A Wins!")
        elif score_b > score_a:
            print(f"Round: {i} {score_a} VS {score_b} → Team B Wins!")
        else:
            print(f"Round: {i} {score_a} VS {score_b} → DRAW!")
    if total_a > total_b:
        winner = "Team A wins!"
    elif total_b > total_a:
        winner= "Team B Wins!"
    else:
        winner= "Draw!"
    return f"Total: Team A: {total_a} | Team B {total_b} | Winner: {winner}"
print(compare_teams([85, 92, 78], [90, 88, 78]))

scores = [45, 78, 23, 91, 50, 63]
print(any(score > 90 for score in scores))

print(all(score >= 50 for score in scores))

orders = [{"item": "burger", "paid": True}, {"item": "fries", "paid": True}, {"item": "drink", "paid": False}]

print(any(order for order in orders if order["paid"] == False))
print(all(order for order in orders if order["paid"] == True))

def validate_record(record: dict) -> bool:
        return all(value is not None and value != "" for value in record.values())
print(validate_record({"name": "Davis", "age": 25, "city": "London"}))
print(validate_record({"name": "Davis", "age": None, "city": "London"}))
print(validate_record({"name": "", "age": 25, "city": "London"}))

