import json

from src.exporter import export_files


def search_employee(employees):
    employee_id = input("Enter Employee ID: ").strip().upper()

    for employee in employees:
        if employee.employee_id.upper() == employee_id:
            print("\nEmployee found:")
            print(json.dumps(employee.to_dict(), indent=4))
            print("Full Name:", employee.full_name())
            print("Years of Service:", employee.years_of_service())
            return

    print("Employee not found.")


def filter_employees(employees):
    department = input(
        "Enter department (or All): "
    ).strip().lower()

    status = input(
        "Enter status (or All): "
    ).strip().lower()

    results = []

    for employee in employees:
        department_match = (
            department == "all"
            or (employee.department or "").lower() == department
        )

        status_match = (
            status == "all"
            or (employee.status or "").lower() == status
        )

        if department_match and status_match:
            results.append(employee)

    if not results:
        print("\nNo matching employees found.")
        return

    print(f"\nMatching employees: {len(results)}\n")

    print(f"{'ID':<12}{'Name':<22}{'Department':<15}{'Status':<12}")
    print("-" * 61)

    for employee in results:
        print(
            f"{employee.employee_id:<12}"
            f"{employee.full_name():<22}"
            f"{employee.department or 'Unknown':<15}"
            f"{employee.status or 'Unknown':<12}"
        )


def show_menu(employees, report, output_path):
    while True:
        print("\n====================================")
        print("   EMPLOYEE DATA CLEANER & REPORT")
        print("====================================")
        print("1. View summary report")
        print("2. Search employee by ID")
        print("3. Filter employees")
        print("4. Export files")
        print("5. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            print(json.dumps(report, indent=4))

        elif choice == "2":
            search_employee(employees)

        elif choice == "3":
            filter_employees(employees)

        elif choice == "4":
            export_files(employees, report, output_path)

        elif choice == "5":
            print("Thank you! Exiting application.")
            break

        else:
            print("Invalid choice. Please enter 1 to 5.")