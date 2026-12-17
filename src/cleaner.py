import logging
from datetime import datetime


# Check for missing values
def is_missing(value):
    return value is None or str(value).strip().upper() in ("", "N/A")


# Split department and region
def clean_department_region(value, employee_id):
    try:
        department, region = value.split("-", 1)

        if not department.strip() or not region.strip():
            raise ValueError("Department or region is empty")

        return department.strip(), region.strip()

    except (ValueError, AttributeError):
        logging.error(
            f"{employee_id}: Invalid Department_Region - {value}"
        )
        return None, None


# Convert date to YYYY-MM-DD
def clean_date(value, employee_id):
    if is_missing(value):
        return None

    try:
        date = datetime.strptime(value.strip(), "%m/%d/%Y")
        return date.strftime("%Y-%m-%d")

    except ValueError:
        logging.error(
            f"{employee_id}: Invalid Join_Date - {value}"
        )
        return None


# Convert salary to float
def clean_salary(value, employee_id):
    if is_missing(value):
        return None

    try:
        return float(value)

    except (ValueError, TypeError):
        logging.error(
            f"{employee_id}: Invalid Salary - {value}"
        )
        return None


# Convert age to integer
def clean_age(value, employee_id):
    if is_missing(value):
        return None

    try:
        return int(value)

    except (ValueError, TypeError):
        logging.error(
            f"{employee_id}: Invalid Age - {value}"
        )
        return None


# Remove minus sign and validate phone number
def clean_phone(value, employee_id):
    phone = "" if value is None else str(value).strip()

    phone = phone.removeprefix("-")

    if len(phone) != 10 or not phone.isdigit():
        logging.warning(
            f"{employee_id}: Invalid Phone - {value}"
        )

    return phone


# Clean all employee records
def clean_employees(employees):
    cleaned_employees = []

    for employee in employees:
        cleaned = employee.copy()

        employee_id = employee["Employee_ID"]

        # Split department and region
        department, region = clean_department_region(
            employee["Department_Region"], employee_id
        )

        cleaned.pop("Department_Region")
        cleaned["Department"] = department
        cleaned["Region"] = region

        # Clean joining date
        cleaned["Join_Date"] = clean_date(
            employee["Join_Date"], employee_id
        )

        # Clean salary
        cleaned["Salary"] = clean_salary(
            employee["Salary"], employee_id
        )

        # Clean age
        cleaned["Age"] = clean_age(
            employee["Age"], employee_id
        )

        # Clean phone number
        cleaned["Phone"] = clean_phone(
            employee["Phone"], employee_id
        )

        cleaned_employees.append(cleaned)

    return cleaned_employees