from contextlib import closing
from werkzeug.security import check_password_hash
from database import get_db_connection

# Authenticate a user using a parameterized query
def authenticate(username, password):
    with closing(get_db_connection()) as conn:
        cursor = conn.cursor()
        query = """
            SELECT id, username, password_hash, role
            FROM users
            WHERE username = ?
        """
        cursor.execute(query, (username,))
        user = cursor.fetchone()
        if user and check_password_hash(
            user["password_hash"], password
        ):
            return user
        return None

# Secure employee search using a parameterized query
def search_employees(search):
    with closing(get_db_connection()) as conn:
        cursor = conn.cursor()

        # User input is passed separately from the
        # SQL statement to prevent SQL injection.
        query = """
            SELECT id, first_name, last_name,
                   department, salary
            FROM employees
            WHERE first_name = ?
        """
        print("[SECURE] Executing parameterized SQL query:")
        print(query)
        cursor.execute(query, (search,))
        return cursor.fetchall()

# End of File