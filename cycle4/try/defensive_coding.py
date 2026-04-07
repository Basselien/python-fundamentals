import logging
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)

# terminal handler
console = logging.StreamHandler()
console.setLevel(logging.DEBUG)

# file handler
file = logging.FileHandler("defensive.log")
file.setLevel(logging.DEBUG)

# format for both
formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
console.setFormatter(formatter)
file.setFormatter(formatter)

logger.addHandler(console)
logger.addHandler(file)

def process_order(order:dict):
    if not order:
        raise ValueError("Order cannot be empty")
    if not isinstance(order,dict):
        raise TypeError("Order must be in a Dictionary")
    if "item" not in order:
        raise KeyError("Item must be included")
    if "quantity" not in order:
        raise KeyError("Quantity must be included")
    if "price" not in order:
        raise KeyError("Price must be included")
    item = order["item"]
    logger.info(f"Processing order for: {item}")

def validate_user(user: dict) -> list[str]:
    error = []
    if "name" not in user:
        error.append("missing name")
    elif not user["name"]:
        error.append("Name cannot be empty")
    if "email" not in user:
        error.append("Missing email address")
    elif "@" not in user["email"]:
        error.append("Missing @ symbol")
    if "age" not in user:
        error.append("Missing age")
    elif not isinstance(user["age"],int):
        error.append("Age must be a number")
    elif user["age"]< 18 or user["age"] > 100:
        error.append("Age must be between 18 and 100")
    if "country" not in user:
        error.append("Missing Country")
    elif not user["country"]:
        error.append("Country cannot be empty")
    return error

def run_pipeline(records: list):
    valid = 0
    invalid = 0
    for record in records:
        errors = validate_user(record)
        if not errors:
            valid +=1
            logger.info("Valid user")
        else:
            invalid +=1
            logger.warning(f"Invalid user{errors}")

    return valid, invalid


records = [
    {"name": "Davis", "email": "davis@email.com", "age": 25, "country": "Egypt"},
    {"name": "", "email": "notanemail", "age": 150, "country": ""},
    {"name": "Jasmine", "email": "jasmine@email.com", "age": 30, "country": "UK"},
    {"name": "Smith", "email": "smithemail.com", "age": 17, "country": "USA"},
    {"name": "Johnson", "email": "johnson@email.com", "age": 45, "country": "UAE"},
]

valid, invalid = run_pipeline(records)
print(f"Valid: {valid} | Invalid: {invalid}")