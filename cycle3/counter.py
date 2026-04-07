from collections import Counter
from itertools import count
from collections import defaultdict
logs = ["ERROR", "INFO", "ERROR", "WARNING", "INFO", "ERROR", "INFO", "CRITICAL"]

c = Counter(logs)
print(c.most_common(2))
print(c)


transactions = [{"category": "Food", "amount": 45.50}, {"category": "Transport", "amount": 12.00}, {"category": "Food", "amount": 8.99}, {"category": "Transport", "amount": 25.50}, {"category": "Entertainment", "amount": 55.00}]
d = defaultdict(list)
for item in transactions:
    d[item["category"]].append(item["amount"])
print(d)

dict_int = defaultdict(int)
for item in transactions:
    dict_int[item["category"]] += item["amount"]
print(dict_int)


co = Counter("automation pipeline scripts")
print(co.most_common(3))

from itertools import groupby

data = [{"level": "ERROR", "msg": "failed"}, {"level": "ERROR", "msg": "timeout"}, {"level": "INFO", "msg": "started"}]
data.sort(key=lambda x: x["level"])

for level, group in groupby(data, key=lambda x: x["level"]):
    print(level, list(group))

logs = [
    {"level": "ERROR", "message": "Connection failed"},
    {"level": "INFO", "message": "Server started"},
    {"level": "ERROR", "message": "Timeout"},
    {"level": "WARNING", "message": "Low memory"},
    {"level": "INFO", "message": "Request received"},
]

logs.sort(key = lambda x: x["level"])
for level, group in groupby(logs, key = lambda x: x["level"]):
    print(level, list(group)) 
 

numbers = [1, 1, 2, 2, 2, 3, 1, 1]

for number, group in groupby(numbers):
    print(number, list(group))

    