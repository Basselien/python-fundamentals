scores = {"Davis": 85, "Jasmine": 45, "Okobolo": 72, "Smith": 55}

passing = {key:value for (key,value) in scores.items() if value >= 60}
print(passing)

rounds = {key: value + 5 for (key, value) in scores.items()}
print(rounds)

items = [("burger", 10.00), ("fries", 5.00), ("drink", 3.00)]
# 20% discount applied

discount = {name: price - (price*20/100) for name, price in items}
print(discount)