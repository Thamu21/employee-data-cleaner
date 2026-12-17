from datetime import date


class Employee:

    def __init__(self, data):
        self.employee_id = data["Employee_ID"]
        self.first_name = data["First_Name"]
        self.last_name = data["Last_Name"]
        self.age = data["Age"]
        self.department = data["Department"]
        self.region = data["Region"]
        self.status = data["Status"]
        self.join_date = data["Join_Date"]
        self.salary = data["Salary"]
        self.email = data["Email"]
        self.phone = data["Phone"]
        self.performance_score = data["Performance_Score"]
        self.remote_work = data["Remote_Work"]

    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def years_of_service(self):
        if self.join_date is None:
            return None

        joined = date.fromisoformat(self.join_date)
        today = date.today()

        years = today.year - joined.year

        if (today.month, today.day) < (joined.month, joined.day):
            years -= 1

        return years

    def to_dict(self):
        return {
            "Employee_ID": self.employee_id,
            "First_Name": self.first_name,
            "Last_Name": self.last_name,
            "Age": self.age,
            "Department": self.department,
            "Region": self.region,
            "Status": self.status,
            "Join_Date": self.join_date,
            "Salary": self.salary,
            "Email": self.email,
            "Phone": self.phone,
            "Performance_Score": self.performance_score,
            "Remote_Work": self.remote_work
        }