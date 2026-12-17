import csv
import json
from pathlib import Path


def export_csv(employees, output_path):
    file_path = output_path / "cleaned_employees.csv"

    if not employees:
        print("No employee records to export.")
        return

    records = [employee.to_dict() for employee in employees]

    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=records[0].keys()
        )

        writer.writeheader()
        writer.writerows(records)

    print(f"CSV exported: {file_path}")


def export_json(report, output_path):
    file_path = output_path / "summary.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4)

    print(f"JSON exported: {file_path}")


def export_files(employees, report, output_path):
    output_path = Path(output_path)

    try:
        output_path.mkdir(parents=True, exist_ok=True)

        export_csv(employees, output_path)
        export_json(report, output_path)

        print("\nExport completed successfully!")

    except (OSError, ValueError, TypeError) as error:
        print(f"Export failed: {error}")