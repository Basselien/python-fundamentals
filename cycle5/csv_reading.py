import csv
from pathlib import Path

import csv

data = [
    {"name": "Davis", "city": "Cairo", "salary": 75000},
    {"name": "Jasmine", "city": "London", "salary": 90000},
    {"name": "Smith", "city": "Dubai", "salary": 85000},
]

def read_csv(filepath: str) -> list[dict]:
    rows = []
    with open(filepath, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
        return rows

def write_csv(filepath: str, data: list[dict], fieldnames: list) -> None:
    with open(filepath, 'w',newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

# read test.csv
data = read_csv("test.csv")

# add 1 to each age
for row in data:
    row["age"] = int(row["age"]) + 1

# write to output2.csv
write_csv("output2.csv", data, fieldnames=["name", "email", "age", "city"])

# verify by reading back
print(read_csv("output2.csv"))



