# Employee Data Cleaner & Report

A Core Python application that cleans messy employee data,
generates statistical reports, and provides an interactive
command-line interface for searching and filtering employees.

## Features

- Read and inspect CSV data.
- Identify missing values.
- Split department and region.
- Standardize joining dates.
- Convert salary and age into appropriate data types.
- Clean and validate phone numbers.
- Calculate employee years of service using OOP.
- Generate department-wise salary statistics.
- Identify the top five highest-paid active employees.
- Detect repeated email addresses.
- Search and filter employee records.
- Export cleaned CSV and JSON reports.
- Record errors and warnings.
- Automated unit testing.

## Technologies Used

- Python 3
- CSV
- JSON
- Datetime
- Collections
- Statistics
- Logging
- Pathlib
- Unittest

Only Python's standard library is used.
No Pandas, NumPy, or external dependencies are required.

## Dataset

- Total records: 1,020
- Original columns: 12
- Cleaned columns: 13
- Missing age values: 211
- Missing salary values: 24

Source: Kaggle - Messy Employee Dataset

## Project Structure

```text
employee-data-cleaner/
├── data/
│   └── Messy_Employee_dataset.csv
├── src/
│   ├── __init__.py
│   ├── reader.py
│   ├── cleaner.py
│   ├── employee.py
│   ├── report.py
│   ├── menu.py
│   └── exporter.py
├── tests/
│   ├── __init__.py
│   └── test_cleaner.py
├── output/
│   ├── cleaned_employees.csv
│   ├── summary.json
│   └── errors.log
├── .gitignore
├── README.md
└── main.py
```

## How to Run

Run the following command from the project directory:

```bash
python main.py
```

## Menu Options

1. View summary report
2. Search employee by ID
3. Filter employees
4. Export files
5. Exit

## Run Unit Tests

```bash
python -m unittest discover -s tests -v
```

The project includes 12 unit tests covering data cleaning,
missing values, type conversions, and error logging.

## Output Files

- cleaned_employees.csv: Cleaned employee records.
- summary.json: Statistical analysis.
- errors.log: Data validation errors and warnings.

Select option 4 to generate the CSV and JSON files.

## Key Findings

- Total employees: 1,020
- Active employees: 352
- Pending employees: 356
- Inactive employees: 312
- Largest department: DevOps (189 employees)
- Largest region: California (187 employees)
- Repeated email addresses: 64

## Data Cleaning Decisions

- Missing ages and salaries are represented as None.
- Missing salaries are excluded from salary calculations.
- Invalid phone numbers are logged without deleting records.
- Repeated email addresses are reported, not removed.
- The original dataset remains unchanged.

## Author

