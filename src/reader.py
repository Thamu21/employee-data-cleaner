import csv

def read_csv(file_path):
    with open(file_path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        columns = reader.fieldnames
        employees = list(reader)
    return employees, columns


def inspect_data(employees, columns):
    print("Total row:",len(employees))
    print("Total columns:", len(columns))

    print("\nColumn Names:")

    for column in columns:
        print(column)

    print("\nMissing values:")

    for column in columns:
        count = 0

        for employee in employees:
            value=employee[column]

            if value is None or value.strip().upper() in ("", "N/A"):
                count+=1

        print(f"{column}: {count}")