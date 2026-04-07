raw_records = [
    "2026-03-15, Davis, davis@email.com, 25, Egypt",
    "2026-03-16, , jasmine@email.com, 30, UK",
    "2026-03-17, Okobolo, okobolo_email.com, 17, Nigeria",
    "2026-03-18, Smith, smith@email.com, abc, USA",
    "2026-03-19, Johnson, johnson@email.com, 45, UAE",
    "2026-03-20, , , 200, ",
    "2026-03-21, Lisa, lisa@email.com, 28, France",
]
import logging 
from contextlib import contextmanager
from datetime import date, datetime
from datetime import datetime, timedelta

class RecordParseError(Exception):
    pass
class RecordValidationError(Exception):
    pass
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# terminal handler
console = logging.StreamHandler()
console.setLevel(logging.DEBUG)

# file handler
file = logging.FileHandler("pipeline.log")
file.setLevel(logging.DEBUG)

# format for both
formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
console.setFormatter(formatter)
file.setFormatter(formatter)

logger.addHandler(console)
logger.addHandler(file)

@contextmanager
def parsing_context(line):
    logger.info(f"Parsing record: {line}")
    try:
        yield
        logger.info(f"Parse complete: {line}")
    except Exception:
        logger.error(f"Parse failed: {line}")
        raise RecordParseError("Parse failed")
    
def parse_record(line:str) -> dict:
    with parsing_context(line):
        parts =[p.strip() for p in line.split(",")]
        date, name, email, age, country = parts
        return {
            "date": date,
            "name": name,
            "email": email,
            "age": age,
            "country": country
        }
def validate_record(record: dict) -> list[str]:
    error = []
    if "name" not in record:
        error.append("Missing name")
    elif not record["name"]:
        error.append("Name cannot be empty")
    if "email" not in record:
        error.append("Missing Email Address")
    elif "@" not in record["email"]:
        error.append("Invalid Email Address")
    if "age" not in record:
        error.append("Missing age")
    else:
        try:
            age = int(record["age"])
            if age < 18 or age > 100:
                error.append("Age must be between 18 and 100")
        except ValueError:
            error.append("Age must be a number")
    if "country" not in record:
        error.append("Missing country")
    elif not record["country"]:
        error.append("Country cannot be empty")
    if "date" not in record:
        error.append("Missing Date")
    else:
        try:
            datetime.strptime(record["date"],"%Y-%m-%d")
        except ValueError:
            error.append("Invalid date format")
    return error

def process_batch(lines:list) -> tuple:
    valid_records = []
    rejected_records =[]
    for line in lines:
        try:
            record = parse_record(line)
        except RecordParseError:
            logger.error(f"Failed to parse: {line}")
            rejected_records.append(line)
            continue
        errors = validate_record(record)
        if errors:
            logger.warning(f"invalid record: {errors}")
            rejected_records.append(record)
        else:
            logger.info(f"Valid record: {record['name']}")
            valid_records.append(record)
    return(valid_records, rejected_records)

def generate_audit_report(valid, rejected) -> str:
    return (
        f"=== AUDIT REPORT ===\n"
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        f"Valid records: {len(valid)}\n"
        f"Rejected records: {len(rejected)}\n"
        f"===================="
    )

def run_pipeline(raw_records: list) -> None:
    valid, rejected = process_batch(raw_records)
    report = generate_audit_report(valid,rejected)
    print(report)
    logger.info("Pipeline complete")
run_pipeline(raw_records)
