from Consolidation7.exceptions import TransformationError
from collections import defaultdict, Counter
import logging

logger = logging.getLogger(__name__)


def _convert_field(row: dict, field: str, cast, source: str) -> None:
    """Convert a single field in-place. Raises TransformationError on missing or invalid value."""
    try:
        row[field] = cast(row[field])
    except KeyError:
        raise TransformationError(f"Missing expected column in {source} row: '{field}'")
    except ValueError:
        raise TransformationError(f"Invalid value in {source} row for '{field}': {row.get(field)!r}")


def process_sales_row(row: dict) -> dict:
    """Convert quantity to int and unit_price to float, then calculate total_revenue."""
    _convert_field(row, "quantity", int, "sales")
    _convert_field(row, "unit_price", float, "sales")
    row["total_revenue"] = row["quantity"] * row["unit_price"]
    return row


def process_product_row(row: dict) -> dict:
    """Convert cost_price to float."""
    _convert_field(row, "cost_price", float, "product")
    return row


def process_salespeople_row(row: dict) -> dict:
    """Convert target_monthly to float."""
    _convert_field(row, "target_monthly", float, "salespeople")
    return row

def aggregate(sales: list[dict], products: list[dict], salespeople: list[dict]) -> dict:
    """
    Join and aggregate all three datasets.

    Returns a dict with keys: total_revenue_per_product, profit_per_product,
    top_5_products_by_revenue, revenue_per_category, performance_per_salesperson,
    top_performer, underperformer, month_over_month_revenue, negative_margin_products.
    """
    product_lookup = {p["product_id"]: p for p in products}
    revenue_per_product = defaultdict(float)
    profit_per_product = defaultdict(float)
    revenue_per_category = defaultdict(float)
    revenue_per_salesperson = defaultdict(float)
    revenue_per_month = defaultdict(float)
    negative_margin_products = set()

    for row in sales:
        product_id = row["product_id"]
        salesperson = row["salesperson"]
        month = row["date"][:7]
        product = product_lookup.get(product_id)
        if product is None:
            logger.warning(f"Product not found in products data: {product_id}")

        revenue_per_month[month] += row["total_revenue"]
        revenue_per_salesperson[salesperson] += row["total_revenue"]

        if product:
            revenue_per_product[product_id] += row["total_revenue"]
            revenue_per_category[product["category"]] += row["total_revenue"]
            profit_per_product[product_id] += row["total_revenue"] - (row["quantity"] * product["cost_price"])
            if product["cost_price"] > row["unit_price"]:
                negative_margin_products.add(product_id)

    top_5 = Counter(revenue_per_product).most_common(5)

    performance = {}
    for sp in salespeople:
        name = sp["name"]
        total_sales = revenue_per_salesperson.get(name, 0.0)
        pct = (total_sales / sp["target_monthly"] * 100) if sp["target_monthly"] > 0 else 0.0
        performance[name] = {"total_sales": total_sales, "pct_of_target": pct}

    active = {name: stats for name, stats in performance.items() if stats["total_sales"] > 0}
    top_performer = max(active, key=lambda name: active[name]["pct_of_target"]) if active else None
    underperformer = min(active, key=lambda name: active[name]["pct_of_target"]) if active else None

    return {
        "total_revenue_per_product": dict(revenue_per_product),
        "profit_per_product": dict(profit_per_product),
        "top_5_products_by_revenue": top_5,
        "revenue_per_category": dict(revenue_per_category),
        "performance_per_salesperson": performance,
        "top_performer": top_performer,
        "underperformer": underperformer,
        "month_over_month_revenue": dict(revenue_per_month),
        "negative_margin_products": list(negative_margin_products),
    }
