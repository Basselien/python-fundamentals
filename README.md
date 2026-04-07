# Python Fundamentals — 30-Day Curriculum

A structured 30-day Python learning curriculum completed in April 2026. Built from scratch across 6 progressive cycles, ending with a production-grade multi-file data pipeline.

**Author:** Bassel Tarek  
**GitHub:** [github.com/Basselien](https://github.com/Basselien)  
**Stack:** Python 3.14 · VS Code · macOS

---

## What This Repo Contains

This repository documents a complete Python fundamentals curriculum built across 6 cycles. Each cycle introduced new concepts and ended with a consolidation project that applied everything learned up to that point. The final project — a multi-file Business Intelligence pipeline — was built entirely from scratch on Day 30 without references.

---

## Curriculum Structure

### Cycle 1 — Core Data Types & Control Flow
`cycle1/`

Covered variables, types, truthy/falsy logic, string manipulation, lists, dictionaries, and nested data structures. Built a student performance analyzer as the consolidation project.

**Files:**
- `practice.py` — variables, types, arithmetic, string drills
- `student_analyzer.py` — consolidation: student data report using dicts and lists

---

### Cycle 2 — Functions & Structure
`cycle2/`

Covered function parameters, `*args`, `**kwargs`, lambda expressions, closures, type hints, docstrings, guard clauses, and exception handling patterns.

**Files:**
- `1_parameters.py` — function basics, parameters, return values
- `2_*args_**Kwargs_lambda.py` — variable arguments and lambda functions
- `3_closure.py` — closure patterns and function factories
- `4_value_error.py` — exception handling, try/except, guard clauses
- `5_Modular_Thinking.py` — separating logic into clean, reusable functions

---

### Cycle 3 — File Handling & Data Structures
`cycle3/`

Covered list comprehensions, dictionary comprehensions, for loops, sorting with key functions, `enumerate`, `Counter`, and file I/O patterns.

**Files:**
- `for_loops.py` — loop patterns and iteration
- `list_comprehensions.py` — filtering and transforming with list comprehensions
- `dictionary_comprehensions.py` — dict comprehensions and transformations
- `sorting_unpackaging.py` — sorting with key functions, tuple unpacking
- `enumerate.py` — indexed iteration patterns
- `counter.py` — collections.Counter for frequency analysis
- `log_file_analyzer.py` — consolidation: reading and analyzing a log file

---

### Cycle 4 — CLI & Project Organization
`cycle4/`

Covered `argparse`, `__main__` structure, `datetime`, `collections` (Counter, defaultdict), logging, and defensive coding patterns.

**Files:**
- `date_time.py` — datetime usage, formatting, timestamped outputs
- `consolidation_4.py` — CLI tool with argparse and logging
- `try/` — focused exercises on exception handling patterns:
  - `except.py` — try/except/else/finally patterns
  - `defensive_coding.py` — guard clauses and input validation
  - `login_validator.py` — validation logic with custom error messages
  - `config_loader.py` — safe file loading with fallbacks
  - `context_manager.py` — with statement and resource management
  - `2FA.py` — two-factor authentication simulation

---

### Cycle 5 — Logic Strengthening
`cycle5/`

Covered `pathlib`, CSV processing, JSON read/write, `itertools`, advanced list/dict transformations, and edge case stress testing. Built a 3-command CLI pipeline as the consolidation project.

**Files:**
- `1_path_IO.py` — pathlib for file and folder operations
- `csv_reading.py` — reading and writing CSV with the csv module
- `JSON.py` — JSON serialization and deserialization
- `CLI.py` — argparse CLI patterns
- `path_csv_IO.py` — combining pathlib with CSV processing
- `consolidation5.py` — 3-command CLI pipeline (process, validate, report) for employee CSV data
- `data/` — test CSV files used by the pipeline

---

### Cycle 6 — Integration & Preparation
`cycle6/`

Applied all previous concepts to a new domain. Built a bookstore sales pipeline from scratch as a cold-build exercise — no starter code, no references.

**Files:**
- `book_sales.py` — complete CLI pipeline for bookstore sales data with parse, validate, report commands

---

### Final Project — Business Intelligence Pipeline
`Consolidation7/`

A production-grade multi-file BI pipeline built on Day 30 without references. Processes three CSV files (sales, products, salespeople), joins them, runs calculations, and generates structured reports.

**Architecture:**
```
Consolidation7/
├── bi_pipeline.py      # CLI entry point — argparse, logging setup, command dispatch
├── processor.py        # Data parsing, type conversion, gross_pay + profit calculations
├── validator.py        # Row-level validation for all three data sources
├── reporter.py         # JSON, CSV, and .txt report generation
├── exceptions.py       # Custom exception hierarchy (PipelineError, ValidationError, etc.)
├── utils.py            # Shared file opening utility with error handling
├── data/               # Test CSV files including edge cases
└── README.md           # Project-specific documentation
```

**Features:**
- Full CLI with `run` and `validate` subcommands
- Custom exception hierarchy with proper inheritance
- Logging to both console and file with timestamps
- Exit codes: 0 success, 1 partial errors, 2 fatal failure
- Handles missing files, malformed rows, empty datasets, permission errors
- Type hints and Google-style docstrings on all functions
- Stress-tested with empty files, missing columns, and wrong file types

**Run it:**
```bash
python bi_pipeline.py run --sales data/sales.csv --products data/products.csv --salespeople data/salespeople.csv --output report/
python bi_pipeline.py validate --sales data/sales.csv --products data/products.csv --salespeople data/salespeople.csv
```

---

### Pre-Cycle Projects
`pre_cycle/`

Built before the formal curriculum began. Small projects done independently to explore Python before starting the structured path.

**Files:**
- `movie_picker/app.py` — a watchlist and movie recommendation CLI tool

---

### Additional Data & Experiments
`data/` · `macro_data/`

Supplementary files used during exercises — sample CSVs, report outputs, and headlines collected during macro data exploration.

---

## Key Skills Demonstrated

- Clean Python architecture: single-responsibility functions, modular design
- Custom exception hierarchies with proper inheritance
- CLI tools with argparse including subcommands and guard clauses
- File I/O: CSV, JSON, pathlib, text files
- Error handling: try/except with `as e`, meaningful log messages, exit codes
- Data structures: list/dict comprehensions, Counter, defaultdict, sorting with key functions
- Type hints and docstrings on all production code
- Logging to file and console with formatters
- Defensive coding: guard clauses, edge case handling, staleness detection

---

## What Came Next

After completing this curriculum, moved into Python automation engineering — building API pipelines with `requests`, connecting Python to n8n for workflow automation, and constructing a daily market intelligence system.

→ See: [week0-python-bridge](https://github.com/Basselien/week0-python-bridge) for the automation work that followed.

---

*Completed April 2026*
