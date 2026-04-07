import argparse 
from pathlib import Path
import csv
import logging
import json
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
    with open(output_path, 'w', encoding="utf-8") as f:
     json.dump(rows, f, indent=2)


        
            

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input",required=True, help="path to the input csv file")
    parser.add_argument("--output",default="output.json", help="output of path")
    args = parser.parse_args()
    process_payroll(args.input, args.output)
    





