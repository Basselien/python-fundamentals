import json
from datetime import datetime
data = {
    "name": "Davis",
    "age": 25,
    "skills": ["Python", "SQL", "Tableau"],
    "active": True
}



from pathlib import Path
data = {"name": "Davis", "age": 25, "skills": ["Python", "SQL"]}



def save_to_json(data, filepath: str) -> None:
    with open(filepath, "w", encoding = "utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def load_from_json(filepath: str) -> dict:
    with open(filepath, "r", encoding="utf-8") as f:
        loaded = json.load(f)
    return loaded

payroll_data = [
    {"name": "Davis", "department": "Sales", "hours_worked": "160", "hourly_rate": "25", "total": 4000},
    {"name": "Jasmine", "department": "Tech", "hours_worked": "175", "hourly_rate": "40", "total": 7000},
    {"name": "Okobolo", "department": "HR", "hours_worked": "150", "hourly_rate": "30", "total": 4500},
]

save_to_json(payroll_data, "payroll.json")
loaded = load_from_json("payroll.json")
print(loaded)

def prepare_n8n_payload(records: list) -> str:
    for record in records:
        record["processed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return json.dumps(records)

print(prepare_n8n_payload(payroll_data))

    
