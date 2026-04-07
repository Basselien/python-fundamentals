from math import log


numbers = [12, 45, 7, 89, 23, 67, 4, 91]
above50 = [num for num in numbers if num > 50 ]
print(above50)

names = ["  davis  ", "  JASMINE  ", "  okobolo  "]
# clean each name — strip and lowercase
clean_name = [name.strip().lower() for name in names]
print(clean_name)

orders = [
    {"item": "burger", "amount": 5.99, "valid": True},
    {"item": "fries", "amount": 2.49, "valid": False},
    {"item": "drink", "amount": 1.99, "valid": True},
]
# get only the amounts from valid orders
valid_order = [a['amount'] for a in orders if a['valid'] == True]
print(valid_order)

numbers = [3, 15, 8, 42, 11, 27, 6, 33]
divis3 = [ num for num in numbers if num % 3 == 0]
print(divis3)

names = ["davis", "jasmine", "okobolo", "smith"]
capitalize = [name.capitalize() for name in names]
print(capitalize)

prices = [10.5, 23.99, 5.0, 14.75, 8.25]
discount = [price - (price * 10 / 100) for price in prices]
print(discount)

students = [
    {"name": "Davis", "score": 85},
    {"name": "Jasmine", "score": 45},
    {"name": "Okobolo", "score": 72},
    {"name": "Smith", "score": 55},
    {"name": "Johnson", "score": 91},
]

passed = [student["name"] for student in students if student["score"] >=60]
print(passed)

# expected output
[
    {"name": "Davis", "grade": "Pass"},
    {"name": "Jasmine", "grade": "Fail"},
    ...
]
new =[{"name": student["name"], "grade": "Pass" if student["score"] >= 60 else "Fail"} for student in students]
print(new)

filter_new = [student["name"] for student in students if student["score"] >= 60]
print(filter_new)

orders = [
    {"customer": "Davis", "items": ["burger", "fries", "drink"], "total": 12.50, "paid": True},
    {"customer": "Jasmine", "items": ["pizza", "salad"], "total": 18.99, "paid": False},
    {"customer": "Okobolo", "items": ["burger", "drink"], "total": 8.99, "paid": True},
    {"customer": "Smith", "items": ["pasta", "bread", "drink"], "total": 15.00, "paid": False},
]

customer_payed = [order["customer"] for order in orders if order["paid"]== True]
print(customer_payed)

paid_orders = [o for o in orders if o["paid"]]
totals = [o["total"] for o in paid_orders]
print(totals)

item_count = [f"{o['customer']}: {len(o['items'])} items " for o in orders if len(o["items"])]
print(item_count)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 
even = sum(num for num in numbers if num % 2 ==0 )
print(even)

squares = list(num ** 2  for num in numbers if num > 5)
print(squares)

def first_above(numbers, threshold):
    return next((num for num in numbers if num > threshold),None)
print(first_above([10, 25, 3, 47, 8], 20))   # 25
print(first_above([1, 2, 3], 10))              # None

words = ["Hello", "WORLD", "hello", "Python", "world", "PYTHON"]
low = {word.lower() for word in words}
print(low)

orders = [{"category": "Food"}, {"category": "Transport"}, {"category": "Food"}, {"category": "Entertainment"}, {"category": "Transport"}]
uniq = {order["category"] for order in orders}
print(uniq)

list_a = [1, 2, 3, 4, 5, 6]
list_b = [4, 5, 6, 7, 8, 9]

set_a = set(list_a)
set_b = set(list_b)

only_a = {x for x in list_a if x not in set_b}    # only in list_a
only_b = {x for x in list_b if x not in set_a}    # only in list_b
both = {x for x in list_a if x in set_b}          # in both

print("Only in A:", only_a)
print("Only in B:", only_b)
print("In both:", both)

