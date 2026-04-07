#The tool has three commands:

#process — reads the CSV, calculates total_revenue per row, writes valid rows to JSON
#validate — reads the CSV, logs all validation errors per row
#report — reads the CSV, logs total units sold and total revenue across all valid rows

#Validation rules:

#title cannot be empty
#quantity_sold must be a positive integer
#price_per_unit must be a positive number (can be float)


import csv
import json
import logging
import argparse

logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

console = logging.StreamHandler()
console.setLevel(logging.DEBUG)

formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
console.setFormatter(formatter)

logger.addHandler(console)

class PipelineError(Exception):
    pass

def parse_row(row: dict) -> dict:
    parsed = {key: value.strip() for key, value in row.items()}
    for field, cast in [("quantity_sold", int), ("price_per_unit", float)]:
        try:
            parsed[field] = cast(parsed[field])
        except ValueError:
            raise PipelineError(f"Invalid {field}")
    parsed["total_revenue"] = parsed["quantity_sold"] * parsed["price_per_unit"]
    return parsed
        
def validate_row(row:dict) -> list[str]:
    errors = []
    if not row["title"]:
        errors.append("title is required")
    if row["quantity_sold"] <= 0:
        errors.append("quantity_sold must be a positive integer")
    if row["price_per_unit"] <= 0:
        errors.append("price_per_unit must be a positive number")
    return errors

def open_file(path):
    try:
        return open(path, 'r', newline="", encoding="utf-8")
    except FileNotFoundError:
        raise PipelineError(f"File not found: {path}")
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
                    logger.error(f"Error parsing row: {e}")
                    continue
                errors = validate_row(parsed)
                if errors:
                    logger.error(f"Validation errors for {parsed['title']}: {errors}")
                    continue
                rows.append(parsed)
        try:
            with open(args.output, 'w', encoding="utf-8") as f:
                json.dump(rows, f, indent=2)
        except OSError as e:
            raise PipelineError(f"Failed to write output: {e}")
        logger.info(f"Processed {len(rows)} rows")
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
                    logger.error(f"Error parsing row: {e}")
                    continue
                errors = validate_row(parsed)
                if errors:
                    logger.error(f"Validation errors for {parsed['title']}: {errors}")
                else:
                    logger.info(f"Row is valid: {parsed['title']}")
            
    except PipelineError as e:
        logger.error(f"Pipeline error: {e}")

def report_command(args):
    try:
        with open_file(args.input) as f:
            reader = csv.DictReader(f)
            rows =[]
            for row in reader:
                try:
                    parsed = parse_row(row)
                except PipelineError as e:
                    logger.error(f"Invalid parse for row: {row} with error: {e}")
                    continue
                errors = validate_row(parsed)
                if errors:
                    logger.error(f"Validation errors for {parsed['title']}: {errors}")
                    continue
                rows.append(parsed)
        total_units = sum(row["quantity_sold"] for row in rows)
        total_revenue = sum(row["total_revenue"] for row in rows)
        logger.info(f"Total units sold: {total_units}")
        logger.info(f"Total revenue: {total_revenue}")
    except PipelineError as e:
        logger.error(f"Pipeline error: {e}")

def parse_args():
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")
    process_parser = subparsers.add_parser("process")
    process_parser.add_argument("--input", required=True, help="path to the input csv file")
    process_parser.add_argument("--output", default="output.json", help="output of path")
    validate_parser = subparsers.add_parser("validate")
    validate_parser.add_argument("--input", required=True, help="path to the input csv file")
    report_parser = subparsers.add_parser("report")
    report_parser.add_argument("--input", required=True, help="path to the input csv file")
    args = parser.parse_args()
    if args.command is None:
        parser.print_help()
        exit(1)
    return args

if __name__ == "__main__":
    args = parse_args()
    if args.command == "process":
        process_command(args)
    elif args.command == "validate":
        validate_command(args)
    elif args.command == "report":
        report_command(args)

        
                
                
