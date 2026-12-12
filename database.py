import sqlite3
from pathlib import Path
from contextlib import closing
from werkzeug.security import generate_password_hash, check_password_hash

# Database File Location
DB_PATH = Path(__file__).resolve().parent / "employees.db"

# Establish A Database Connection
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Initialize The Database
def init_db():
    with closing(get_db_connection()) as conn:
        cursor = conn.cursor()

        # Create The Users Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                role TEXT NOT NULL
            )
        """)

        # Create The Employees Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                department TEXT NOT NULL,
                salary INTEGER NOT NULL
            )
        """)

        # Mock User Accounts
        users = [
            ("admin_test", "AdminTest123!", "Administrator"),
            ("john_test", "JohnTest123!", "Employee"),
            ("sarah_test", "SarahTest123!", "Employee"),
            ("mike_test", "MikeTest123!", "Employee"),
            ("emily_test", "EmilyTest123!", "Employee")
        ]

        # Populate he users table if it is empty
        cursor.execute("SELECT COUNT(*) FROM users")

        if cursor.fetchone()[0] == 0:
            for username, password, role in users:
                cursor.execute("""
                    INSERT INTO users (
                        username,
                        password_hash,
                        role
                    )
                    VALUES (?, ?, ?)
                """, (
                    username,
                    generate_password_hash(password),
                    role
                ))

        # Fictional employee records
        employees = [
            ("Alex", "Morgan", "IT", 95000),
            ("John", "Smith", "Finance", 75000),
            ("Sarah", "Johnson", "Human Resources", 80000),
            ("Mike", "Williams", "Sales", 65000),
            ("Emily", "Brown", "Marketing", 70000),
            ("David", "Miller", "IT", 90000),
            ("Jessica", "Davis", "Finance", 85000),
            ("James", "Wilson", "Sales", 68000),
            ("Ashley", "Taylor", "Marketing", 72000),
            ("Robert", "Anderson", "Human Resources", 78000)
        ]

        # Populate the employees table if it is empty
        cursor.execute("SELECT COUNT(*) FROM employees")
        if cursor.fetchone()[0] == 0:
            cursor.executemany("""
                INSERT INTO employees (
                    first_name,
                    last_name,
                    department,
                    salary
                )
                VALUES (?, ?, ?, ?)
            """, employees)

        # Save database changes
        conn.commit()
    print("Database initialized successfully.")

# Allow the database to be initialized independently
if __name__ == "__main__":
    init_db()