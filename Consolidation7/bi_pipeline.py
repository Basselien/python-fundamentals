import argparse
import logging
import sys
import csv
from pathlib import Path

from Consolidation7.exceptions import PipelineError, TransformationError
from Consolidation7.processor import process_sales_row, process_product_row, process_salespeople_row, aggregate
from Consolidation7.validator import validate_sales_row, validate_product_row, validate_salespeople_row
from Consolidation7.reporter import write_json, write_csv, write_txt
from Consolidation7.utils import open_file

logger = logging.getLogger(__name__)


def setup_logging(log_path: Path) -> None:
    """Configure logging to both console and file. Creates log directory if needed."""
    log_path.parent.mkdir(parents=True, exist_ok=True)
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")

    console = logging.StreamHandler()
    console.setLevel(logging.DEBUG)
    console.setFormatter(formatter)

    file_handler = logging.FileHandler(log_path, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    root = logging.getLogger()
    root.setLevel(logging.DEBUG)
    root.addHandler(console)
    root.addHandler(file_handler)


def load_csv(path: Path, process_fn, validate_fn) -> tuple[list[dict], int]:
    """
    Load, process, and validate a CSV file.

    Returns a tuple of (valid_rows, error_count).
    Raises PipelineError if the file cannot be opened.
    """
    rows = []
    errors = 0
    try:
        with open_file(path) as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    processed = process_fn(row)
                except TransformationError as e:
                    logger.error(f"Parse error in {path.name}: {e}")
                    errors += 1
                    continue
                errs = validate_fn(processed)
                if errs:
                    logger.error(f"Validation errors in {path.name}: {errs}")
                    errors += 1
                    continue
                rows.append(processed)
    except PipelineError as e:
        logger.error(f"Failed to open {path.name}: {e}")
        raise
    return rows, errors


def run_command(args) -> None:
    """Load all CSVs, aggregate, and write outputs. Exits 0 on success, 1 on partial errors, 2 on fatal failure."""
    report_dir = Path("report")
    report_dir.mkdir(parents=True, exist_ok=True)
    total_errors = 0

    try:
        sales, errs = load_csv(Path(args.sales), process_sales_row, validate_sales_row)
        total_errors += errs
        products, errs = load_csv(Path(args.products), process_product_row, validate_product_row)
        total_errors += errs
        salespeople, errs = load_csv(Path(args.salespeople), process_salespeople_row, validate_salespeople_row)
        total_errors += errs
    except PipelineError:
        sys.exit(2)

    if not sales:
        logger.error("No valid sales rows — cannot aggregate.")
        sys.exit(2)

    data = aggregate(sales, products, salespeople)

    try:
        write_json(data, report_dir / "summary.json")
        write_csv(data, report_dir / "summary.csv")
        write_txt(data, report_dir / "report.txt")
    except PipelineError as e:
        logger.error(f"Failed to write outputs: {e}")
        sys.exit(2)

    logger.info("Pipeline complete.")
    sys.exit(1 if total_errors > 0 else 0)


def validate_command(args) -> None:
    """Validate all CSVs without writing outputs. Exits 0 if clean, 1 if errors found, 2 on fatal failure."""
    total_errors = 0
    try:
        for path, process_fn, validate_fn in [
            (Path(args.sales), process_sales_row, validate_sales_row),
            (Path(args.products), process_product_row, validate_product_row),
            (Path(args.salespeople), process_salespeople_row, validate_salespeople_row),
        ]:
            _, errs = load_csv(path, process_fn, validate_fn)
            total_errors += errs
    except PipelineError:
        sys.exit(2)

    if total_errors > 0:
        logger.warning(f"Validation complete: {total_errors} errors found.")
        sys.exit(1)

    logger.info("Validation complete: all rows valid.")
    sys.exit(0)


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments. Prints help and exits 1 if no subcommand is given."""
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")

    for name in ["run", "validate"]:
        p = subparsers.add_parser(name)
        p.add_argument("--sales", required=True)
        p.add_argument("--products", required=True)
        p.add_argument("--salespeople", required=True)

    args = parser.parse_args()
    if args.command is None:
        parser.print_help()
        sys.exit(1)
    return args


if __name__ == "__main__":
    setup_logging(Path("report/pipeline.log"))
    args = parse_args()
    if args.command == "run":
        run_command(args)
    elif args.command == "validate":
        validate_command(args)