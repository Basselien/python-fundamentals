from datetime import datetime

def validate_sales_row(row: dict) -> list[str]:
    """Validate a processed sales row. Returns a list of error strings, empty if valid."""
    errors = []
    date_str = row["date"]
    if not date_str:
        errors.append("Missing date")
    else:
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
        except ValueError:
            errors.append(f"Invalid date format for {date_str}, expected YYYY-MM-DD")
    if not row["product_id"]:
        errors.append("Missing product_id")
    if row["quantity"] <= 0:
        errors.append("quantity must be a positive integer")
    if row["unit_price"] <= 0:
        errors.append("unit_price must be a positive number")
    if not row["salesperson"]:
        errors.append("Missing salesperson")
    return errors

def validate_product_row(row: dict) -> list[str]:
    """Validate a processed product row. Returns a list of error strings, empty if valid."""
    errors = []
    if not row["product_id"]:
        errors.append("Missing product_id")
    if not row["product_name"]:
        errors.append("Missing product_name")
    if not row["category"]:
        errors.append("Missing category")
    if row["cost_price"] <= 0:
        errors.append("cost_price must be a positive number")
    return errors
    
def validate_salespeople_row(row: dict) -> list[str]:
    """Validate a processed salespeople row. Returns a list of error strings, empty if valid."""
    errors = []
    if not row["id"]:
        errors.append("Missing id")
    if not row["name"]:
        errors.append("Missing name")
    if not row["region"]:
        errors.append("Missing region")
    if row["target_monthly"] <= 0:
        errors.append("target_monthly must be a positive number")
    return errors