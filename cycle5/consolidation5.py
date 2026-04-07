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

class PipelineError(Exception):
    pass
class ValidationError(Exception):
    pass


def parse_row(row:dict) -> dict:
    parsed = {key: value.strip() for key, value in row.items()}
    for field in ["hourly_rate", "hours_worked"]:
        try:
            parsed[field]= int(parsed[field])
        except ValueError:
            raise PipelineError(f"Invalid {field}")
    parsed["gross_pay"] = parsed["hourly_rate"] * parsed["hours_worked"]
    return parsed

def validate_row(row: dict) -> list[str]:
    errors = []
    if row["hourly_rate"] <= 0: 
        errors.append("hourly_rate must be greater than 0")
    if row["hours_worked"] < 0 or row["hours_worked"] > 180:
        errors.append("Hours_worked must be between 0 and 180")
    if not row["name"]:
        errors.append("name is required")
    return errors 

def open_file(path):
    try:
        return open(path, 'r', newline="", encoding="utf-8")
    except FileNotFoundError:
        raise PipelineError (f"File not found: {path}")
    except PermissionError:
        raise PipelineError (f"Permission denied: {path}")
    

def process_command(args):
    try:
        with open_file(args.input) as f:
            reader = csv.DictReader(f)
            rows = []
            for row in reader:
                try:
                    parsed = parse_row(row)
                except PipelineError as e:
                    logger.error(f"Row wasn't parsed: {e}")
                    continue
                errors = validate_row(parsed)
                if errors:
                    logger.error(f"Validation errors for {parsed['name']}: {errors}")
                    continue
                rows.append(parsed)
        try:
            with open(args.output, 'w', encoding="utf-8") as f:
                json.dump(rows, f, indent=2)
        except OSError as e:
            raise PipelineError(f"Failed to write output: {e}")
        logger.info(f"processed {len(rows)} rows")
    except PipelineError as e:
        logger.error(f"Pipeline error: {e}")

def validate_command(args):
    try:
        with open_file(args.input) as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    parsed = parse_row(row)
                except PipelineError as e:
                    logger.error(f"Parse failed for row: {row} with error: {e}")
                    continue
                errors = validate_row(parsed)
                if errors:
                    logger.error(f"Validation errors for {parsed['name']}: {errors}")
                else:
                    logger.info("Row is valid")
    except PipelineError as e:
        logger.error(f"Pipeline error: {e}")

def report_command(args):
    try:
        with open_file(args.input) as f:
            reader = csv.DictReader(f)
            rows = []
            for row in reader:
                try:
                    parsed = parse_row(row)
                except PipelineError as e:
                    logger.error(f"Invalid parse for row: {row} with error: {e}")
                    continue
                rows.append(parsed)
        total_gross = sum(row["gross_pay"] for row in rows)
        total_rows = len(rows)
        logger.info(f"Total rows: {total_rows}")
        logger.info(f"Total gross pay: {total_gross}")
    except PipelineError as e:
        logger.error(f"Pipeline error: {e}")

def parse_args():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")
    process_parser = subparsers.add_parser("process")
    process_parser.add_argument("--input",required=True, help="path to the input csv file")
    process_parser.add_argument("--output",default="output.json", help="output of path")
    validate_parser = subparsers.add_parser("validate")
    validate_parser.add_argument("--input",required=True, help="path to the input csv file")
    report_parser = subparsers.add_parser("report")
    report_parser.add_argument("--input",required=True, help="path to the input csv file")
    return parser.parse_args()

def main(args):
    if args.command =="process":
        process_command(args)
    elif args.command == "validate":
        validate_command(args)
    elif args.command == "report":
        report_command(args)

if __name__ == "__main__":
    Path("employees.csv").write_text(
    "name,department,hours_worked,hourly_rate\n"
    "Davis,Sales,160,25\n"
    "Jasmine,Tech,175,40\n"
    "Okobolo,HR,150,30\n"
    "Smith,Sales,168,28\n"
    "Johnson,Tech,180,45\n"
    "Lisa,HR,abc,35\n"
    ",Sales,160,25\n",
    encoding="utf-8"
)
    args = parse_args()
    main(args)




         










    
    


        










    
