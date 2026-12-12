from contextlib import closing
from werkzeug.security import check_password_hash
from database import get_db_connection

# Authenticate a user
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


# Intentionally vulnerable employee search
# WARNING: For isolated educational use only.
def search_employees(search):
    with closing(get_db_connection()) as conn:
        cursor = conn.cursor()

        # Vulnerability: user input is directly
        # incorporated into the SQL query.
        query = f"""
            SELECT id, first_name, last_name,
                   department, salary
            FROM employees
            WHERE first_name = '{search}'
        """
        print("[VULNERABLE] Executing SQL query:")
        print(query)
        cursor.execute(query)
        return cursor.fetchall()
    
# End of File