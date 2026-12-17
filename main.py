import logging
from pathlib import Path

from src.reader import read_csv, inspect_data
from src.cleaner import clean_employees
from src.employee import Employee
from src.report import generate_report
from src.menu import show_menu


def main():
    base_path = Path(__file__).resolve().parent

    file_path = base_path / "data" / "Messy_Employee_dataset.csv"

    output_path = base_path / "output"
    output_path.mkdir(exist_ok=True)

    # Configure logging
    logging.basicConfig(
        filename=output_path / "errors.log",
        level=logging.WARNING,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filemode="w"
    )

    # Phase 1: Read and inspect
    employees, columns = read_csv(file_path)
    inspect_data(employees, columns)

    # Phase 2: Clean data
    cleaned_employees = clean_employees(employees)

    print("\nData cleaning completed!")
    print("Original records:", len(employees))
    print("Cleaned records:", len(cleaned_employees))

    # Phase 3: Create employee objects
    employee_objects = [
        Employee(data) for data in cleaned_employees
    ]

    print("\nEmployee objects created:", len(employee_objects))

    # Phase 4: Generate report
    report = generate_report(employee_objects)

    # Phase 5 & 6: Interactive menu and exports
    show_menu(employee_objects, report, output_path)


if __name__ == "__main__":
    main()