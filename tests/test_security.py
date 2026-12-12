import unittest
import sqlite3
import tempfile

from pathlib import Path
from unittest.mock import patch

import database
import vulnerable
import secure


class TestSecurity(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Create an isolated, temporary test database
        cls.temp_dir = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp_dir.cleanup)

        cls.db_path = (
            Path(cls.temp_dir.name) / "test_employees.db"
        )

        # Redirect database connections to the test database
        cls.db_patch = patch.object(
            database, "DB_PATH", cls.db_path
        )

        cls.db_patch.start()
        cls.addClassCleanup(cls.db_patch.stop)

        # Initialize fictional test records
        database.init_db()

    # ========================================
    # Authentication Tests
    # ========================================

    def test_vulnerable_valid_login(self):
        user = vulnerable.authenticate(
            "john_test", "JohnTest123!"
        )

        self.assertIsNotNone(user)
        self.assertEqual(user["username"], "john_test")

    def test_secure_valid_login(self):
        user = secure.authenticate(
            "john_test", "JohnTest123!"
        )

        self.assertIsNotNone(user)
        self.assertEqual(user["username"], "john_test")

    def test_vulnerable_invalid_password(self):
        user = vulnerable.authenticate(
            "john_test", "IncorrectPassword"
        )

        self.assertIsNone(user)

    def test_secure_invalid_password(self):
        user = secure.authenticate(
            "john_test", "IncorrectPassword"
        )

        self.assertIsNone(user)

    def test_vulnerable_unknown_user(self):
        user = vulnerable.authenticate(
            "unknown_test", "TestPassword"
        )

        self.assertIsNone(user)

    def test_secure_unknown_user(self):
        user = secure.authenticate(
            "unknown_test", "TestPassword"
        )

        self.assertIsNone(user)

    # ========================================
    # Normal Employee Search Tests
    # ========================================

    def test_vulnerable_normal_search(self):
        results = vulnerable.search_employees("John")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["first_name"], "John")
        self.assertEqual(results[0]["last_name"], "Smith")

    def test_secure_normal_search(self):
        results = secure.search_employees("John")

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["first_name"], "John")
        self.assertEqual(results[0]["last_name"], "Smith")

    def test_vulnerable_unknown_employee(self):
        results = vulnerable.search_employees("Unknown")

        self.assertEqual(len(results), 0)

    def test_secure_unknown_employee(self):
        results = secure.search_employees("Unknown")

        self.assertEqual(len(results), 0)

    def test_vulnerable_empty_search(self):
        results = vulnerable.search_employees("")

        self.assertEqual(len(results), 0)

    def test_secure_empty_search(self):
        results = secure.search_employees("")

        self.assertEqual(len(results), 0)

    # ========================================
    # SQL Input Handling Tests
    # ========================================

    def test_vulnerable_single_quote(self):
        # Demonstrate improper SQL input handling
        with self.assertRaises(sqlite3.OperationalError):
            vulnerable.search_employees("'")

    def test_secure_single_quote(self):
        # The quote should be treated as ordinary data
        results = secure.search_employees("'")

        self.assertEqual(len(results), 0)

    def test_vulnerable_apostrophe_in_name(self):
        with self.assertRaises(sqlite3.OperationalError):
            vulnerable.search_employees("O'Connor")

    def test_secure_apostrophe_in_name(self):
        results = secure.search_employees("O'Connor")

        self.assertEqual(len(results), 0)

    def test_secure_sql_keywords(self):
        inputs = [
            "SELECT",
            "WHERE",
            "UNION",
            "DROP",
            "DELETE",
            "INSERT"
        ]

        for search in inputs:
            with self.subTest(search=search):
                results = secure.search_employees(search)

                self.assertEqual(len(results), 0)

    # ========================================
    # Remediation Comparison Tests
    # ========================================

    def test_normal_functionality_preserved(self):
        names = [
            "Alex",
            "John",
            "Sarah",
            "Mike",
            "Emily",
            "David",
            "Jessica",
            "James",
            "Ashley",
            "Robert",
            "Unknown"
        ]

        for name in names:
            with self.subTest(name=name):

                vulnerable_results = [
                    dict(row)
                    for row in
                    vulnerable.search_employees(name)
                ]

                secure_results = [
                    dict(row)
                    for row in
                    secure.search_employees(name)
                ]

                self.assertEqual(
                    vulnerable_results,
                    secure_results
                )

    def test_database_integrity(self):
        # Confirm that fictional records remain intact
        conn = database.get_db_connection()

        try:
            employee_count = conn.execute(
                "SELECT COUNT(*) FROM employees"
            ).fetchone()[0]

            user_count = conn.execute(
                "SELECT COUNT(*) FROM users"
            ).fetchone()[0]

            self.assertEqual(employee_count, 10)
            self.assertEqual(user_count, 5)

        finally:
            conn.close()


# Execute the test suite
if __name__ == "__main__":
    unittest.main(verbosity=2)