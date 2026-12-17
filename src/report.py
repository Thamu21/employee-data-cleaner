from collections import Counter, defaultdict
from statistics import mean


# Count employees by department and status
def employee_counts(employees):
    department_counts = Counter()
    status_counts = Counter()

    for employee in employees:
        department_counts[employee.department] += 1
        status_counts[employee.status] += 1

    return {
        "by_department": dict(department_counts),
        "by_status": dict(status_counts)
    }


# Calculate salary statistics by department
def salary_statistics(employees):
    department_salaries = defaultdict(list)

    for employee in employees:
        if employee.salary is not None:
            department_salaries[employee.department].append(
                employee.salary
            )

    result = {}

    for department, salaries in department_salaries.items():
        result[department] = {
            "average": round(mean(salaries), 2),
            "highest": max(salaries),
            "lowest": min(salaries)
        }

    return result


# Find top 5 highest-paid active employees
def top_paid_employees(employees):
    active_employees = [
        employee for employee in employees
        if employee.status.strip().lower() == "active"
        and employee.salary is not None
    ]

    sorted_employees = sorted(
        active_employees,
        key=lambda employee: employee.salary,
        reverse=True
    )

    return [
        {
            "Employee_ID": employee.employee_id,
            "Full_Name": employee.full_name(),
            "Department": employee.department,
            "Salary": employee.salary
        }
        for employee in sorted_employees[:5]
    ]


# Count employees by joining year
def employees_by_year(employees):
    year_counts = Counter()

    for employee in employees:
        if employee.join_date is not None:
            year = employee.join_date[:4]
            year_counts[year] += 1

    return dict(sorted(year_counts.items()))


# Find region with the most employees
def largest_region(employees):
    region_counts = Counter(
        employee.region
        for employee in employees
        if employee.region is not None
    )

    if not region_counts:
        return None

    region, count = region_counts.most_common(1)[0]

    return {
        "Region": region,
        "Employee_Count": count
    }


# Bonus: Detect repeated email addresses
def repeated_emails(employees):
    email_counts = Counter(
        employee.email.strip().lower()
        for employee in employees
        if employee.email
    )

    duplicates = {
        email: count
        for email, count in email_counts.items()
        if count > 1
    }

    return {
        "Repeated_Email_Count": len(duplicates),
        "Affected_Employees": sum(duplicates.values()),
        "Repeated_Emails": duplicates
    }


# Generate complete summary report
def generate_report(employees):
    return {
        "Total_Employees": len(employees),
        "Employee_Counts": employee_counts(employees),
        "Salary_Statistics": salary_statistics(employees),
        "Top_5_Active_Employees": top_paid_employees(employees),
        "Employees_By_Year": employees_by_year(employees),
        "Largest_Region": largest_region(employees),
        "Email_Analysis": repeated_emails(employees)
    }