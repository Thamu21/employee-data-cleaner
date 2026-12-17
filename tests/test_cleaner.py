import unittest

from src.cleaner import (
    is_missing,
    clean_department_region,
    clean_date,
    clean_salary,
    clean_age,
    clean_phone
)


class TestCleaner(unittest.TestCase):

    def test_missing_empty(self):
        self.assertTrue(is_missing(""))

    def test_missing_na(self):
        self.assertTrue(is_missing("N/A"))

    def test_missing_none(self):
        self.assertTrue(is_missing(None))

    def test_valid_value(self):
        self.assertFalse(is_missing("25"))

    def test_department_region(self):
        result = clean_department_region(
            "DevOps-California", "EMP1000"
        )
        self.assertEqual(result, ("DevOps", "California"))

    def test_date_conversion(self):
        result = clean_date("4/2/2021", "EMP1000")
        self.assertEqual(result, "2021-04-02")

    def test_invalid_date(self):
        with self.assertLogs(level="ERROR"):
            result = clean_date("invalid", "EMP1000")

        self.assertIsNone(result)

    def test_salary_conversion(self):
        result = clean_salary("59767.65", "EMP1000")
        self.assertEqual(result, 59767.65)

    def test_missing_salary(self):
        result = clean_salary("N/A", "EMP1000")
        self.assertIsNone(result)

    def test_age_conversion(self):
        result = clean_age("25", "EMP1000")
        self.assertEqual(result, 25)

    def test_phone_conversion(self):
        result = clean_phone("-1651623197", "EMP1000")
        self.assertEqual(result, "1651623197")

    def test_invalid_phone(self):
        with self.assertLogs(level="WARNING"):
            result = clean_phone("12345", "EMP1000")

        self.assertEqual(result, "12345")


if __name__ == "__main__":
    unittest.main()
    