from dataclasses import field
from pathlib import Path
import csv
import logging

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

console = logging.StreamHandler()
console.setLevel(logging.DEBUG)

formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
console.setFormatter(formatter)

logger.addHandler(console)

Path("employees.csv").write_text(
    "name,department,hours_worked,hourly_rate\n"
    "Davis,Sales,160,25\n"
    "Jasmine,Tech,175,40\n"
    "Okobolo,HR,150,30\n"
    "Smith,Sales,168,28\n"
    "Johnson,Tech,180,45\n",
    encoding="utf-8"
)

def process_payroll(input_path: str, output_path: str) -> None:
    with open(input_path, 'r',newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = []
        for row in reader:
            row["total"] = int(row["hours_worked"]) * int(row["hourly_rate"])
            rows.append(row)
    with open(output_path, 'w') as f:
        writer = csv.DictWriter(f,fieldnames= ["name","department","hours_worked", "hourly_rate", "total"])
        writer.writeheader()
        writer.writerows(rows)
    logger.info(f"Processed {len(rows)} rows")
process_payroll("employees.csv", "payroll_output.csv")


        
            
