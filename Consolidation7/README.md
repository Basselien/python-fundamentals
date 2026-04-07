# BI Pipeline — Consolidation 7

A command-line Business Intelligence pipeline that ingests three CSV data sources, validates and transforms them, joins them, and outputs a multi-format report package.

---

## What it does

The pipeline reads three CSV files — **sales transactions**, **product catalogue**, and **salespeople targets** — then produces nine aggregated analytics:

| Metric | Description |
|---|---|
| Revenue per product | Total revenue (quantity × unit price) grouped by product ID |
| Profit per product | Revenue minus cost of goods sold, per product |
| Top 5 products by revenue | Ranked leaderboard |
| Revenue per category | Aggregated by product category (Electronics, Accessories, Books, …) |
| Salesperson performance | Total sales and % of monthly target achieved, per person |
| Top performer | Salesperson with the highest % of target among those with sales |
| Underperformer | Salesperson with the lowest % of target among those with sales |
| Month-over-month revenue | Total revenue per calendar month (YYYY-MM) |
| Negative-margin products | Products where cost price exceeds unit sale price |

### Output files (written to `report/`)

| File | Format | Contents |
|---|---|---|
| `summary.json` | JSON | Full aggregated dataset — all nine metrics |
| `summary.csv` | CSV | Flat per-product table: `product_id`, `total_revenue`, `profit` |
| `report.txt` | Plain text | Human-readable report covering all metrics |
| `pipeline.log` | Log file | Timestamped INFO/WARNING/ERROR entries from the run |

---

## Project structure

```
Consolidation7/
├── bi_pipeline.py      # Entry point and CLI
├── processor.py        # Type conversion and revenue/profit calculation
├── validator.py        # Row-level validation rules
├── reporter.py         # Write JSON, CSV, and TXT outputs
├── exceptions.py       # PipelineError, TransformationError
├── utils.py            # open_file helper
└── data/
    ├── sales.csv
    ├── products.csv
    └── salespeople.csv
```

---

## How to run

Run all commands from the **repository root** (the directory above `Consolidation7/`), so Python can resolve the package imports.

```bash
# Validate input files (no outputs written)
python -m Consolidation7.bi_pipeline validate \
  --sales Consolidation7/data/sales.csv \
  --products Consolidation7/data/products.csv \
  --salespeople Consolidation7/data/salespeople.csv

# Run the full pipeline and produce reports
python -m Consolidation7.bi_pipeline run \
  --sales Consolidation7/data/sales.csv \
  --products Consolidation7/data/products.csv \
  --salespeople Consolidation7/data/salespeople.csv
```

---

## The three commands

### `validate`

Parses and validates all three input files without writing any output. Use this to check data quality before committing to a full run.

- Exits **0** — all rows are valid
- Exits **1** — one or more rows failed validation (errors logged)
- Exits **2** — a file could not be opened (fatal)

### `run`

Runs the complete pipeline: load → validate → transform → aggregate → write reports. Invalid rows are skipped and logged; the pipeline continues with clean rows.

- Exits **0** — pipeline completed with no errors
- Exits **1** — pipeline completed but some rows were skipped due to errors
- Exits **2** — fatal failure (file unreadable, or no valid sales rows to aggregate)

### (implicit) `--help`

Running the script with no subcommand prints the usage summary and exits 1.

```bash
python -m Consolidation7.bi_pipeline
```

---

## Error handling

Each row goes through two stages before being accepted:

1. **Transformation** — numeric fields are cast to `int`/`float`. A `TransformationError` is raised for missing columns or unconvertible values (e.g. `"abc"` in a quantity field).
2. **Validation** — business rules are checked (e.g. quantity must be positive, date must match `YYYY-MM-DD`). Errors are collected and logged.

Rows that fail either stage are counted and skipped; they never reach the aggregation step. Sales rows that reference a product ID not found in the product catalogue are logged as warnings but are still counted toward revenue and salesperson performance.

---

## Input CSV schemas

**sales.csv**

| Column | Type | Rules |
|---|---|---|
| `date` | string | format `YYYY-MM-DD` |
| `product_id` | string | non-empty |
| `quantity` | int | > 0 |
| `unit_price` | float | > 0 |
| `salesperson` | string | non-empty |

**products.csv**

| Column | Type | Rules |
|---|---|---|
| `product_id` | string | non-empty |
| `product_name` | string | non-empty |
| `category` | string | non-empty |
| `cost_price` | float | >= 0 |

**salespeople.csv**

| Column | Type | Rules |
|---|---|---|
| `name` | string | non-empty |
| `target_monthly` | float | > 0 |
