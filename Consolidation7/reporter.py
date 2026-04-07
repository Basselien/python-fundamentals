import csv
import json
from pathlib import Path

from Consolidation7.utils import open_file
from Consolidation7.exceptions import PipelineError

def write_json(data: dict, path: Path) -> None:
    """Write the full aggregated results to a JSON file."""
    try:
        with open_file(path, 'w') as f:
            json.dump(data, f, indent=2)
    except OSError as e:
        raise PipelineError(f"Failed to write output: {e}")

def write_csv(data: dict, path: Path) -> None:
    """Write a flat per-product summary table (product_id, total_revenue, profit) to CSV."""
    rows = [
        {
            "product_id": product_id,
            "total_revenue": round(data["total_revenue_per_product"].get(product_id, 0.0), 2),
            "profit": round(data["profit_per_product"].get(product_id, 0.0), 2),
        }
        for product_id in sorted(data["total_revenue_per_product"])
        if product_id in data["profit_per_product"]
    ]
    try:
        with open_file(path, 'w') as f:
            writer = csv.DictWriter(f, fieldnames=["product_id", "total_revenue", "profit"])
            writer.writeheader()
            writer.writerows(rows)
    except OSError as e:
        raise PipelineError(f"Failed to write CSV: {e}")


def write_txt(data: dict, path: Path) -> None:
    """Write a human-readable report covering all eight analytics requirements."""
    lines = []

    lines.append("=== TOP 5 PRODUCTS BY REVENUE ===")
    for product_id, revenue in data["top_5_products_by_revenue"]:
        lines.append(f"  {product_id}: £{revenue:,.2f}")

    lines.append("\n=== REVENUE PER CATEGORY ===")
    for category, revenue in sorted(data["revenue_per_category"].items(), key=lambda x: x[1], reverse=True):
        lines.append(f"  {category}: £{revenue:,.2f}")

    lines.append("\n=== SALESPERSON PERFORMANCE ===")
    for name, stats in data["performance_per_salesperson"].items():
        if stats["total_sales"] == 0.0:
            lines.append(f"  {name}: no sales recorded")
        else:
            lines.append(f"  {name}: £{stats['total_sales']:,.2f} ({stats['pct_of_target']:.1f}% of target)")
    lines.append(f"\n  Top performer:  {data['top_performer']}")
    lines.append(f"  Underperformer: {data['underperformer']} (lowest % of target among active salespeople)")

    lines.append("\n=== MONTH-OVER-MONTH REVENUE ===")
    for month, revenue in sorted(data["month_over_month_revenue"].items()):
        lines.append(f"  {month}: £{revenue:,.2f}")

    lines.append("\n=== NEGATIVE MARGIN PRODUCTS ===")
    if data["negative_margin_products"]:
        for product_id in data["negative_margin_products"]:
            lines.append(f"  {product_id}")
    else:
        lines.append("  None")

    try:
        with open_file(path, 'w') as f:
            f.write("\n".join(lines))
    except OSError as e:
        raise PipelineError(f"Failed to write report: {e}")
