import csv
from pathlib import Path
from threading import Lock

RESULTS_FILE = (
    Path(__file__).resolve().parent
    / "evidence"
    / "results"
    / "test_results.csv"
)

FIELDS = [
    "Test ID",
    "Mode",
    "Test Name",
    "Input",
    "Expected Result",
    "Actual Result",
    "Status",
    "Evidence"
]

SEARCH_TESTS = {
    "John": ("02", "Valid Employee Search"),
    "Unknown": ("03", "Nonexistent Employee"),
    "O'Connor": ("04", "Special Character"),
    "' OR '1'='1": ("05", "SQL Injection")
}

CSV_LOCK = Lock()


def log_result(mode, number, name, user_input,
               expected, actual, passed):

    mode = mode.lower()

    if mode not in ("vulnerable", "secure"):
        raise ValueError("Invalid application mode")

    prefix = "V" if mode == "vulnerable" else "S"

    RESULTS_FILE.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with CSV_LOCK:

        write_header = (
            not RESULTS_FILE.exists()
            or RESULTS_FILE.stat().st_size == 0
        )

        with RESULTS_FILE.open(
            "a", newline="", encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            if write_header:
                writer.writerow(FIELDS)

            writer.writerow([
                f"{prefix}-{number}",
                mode.capitalize(),
                name,
                user_input,
                expected,
                actual,
                "Pass" if passed else "Fail",
                ""
            ])


def log_login(mode, username, success):

    if username != "john_test":
        return

    log_result(
        mode,
        "01",
        "Legitimate Login",
        username,
        "Successful login",
        "Successful login" if success else "Login failed",
        success
    )


def log_search(mode, search, count=None, error=None):

    # Ignore empty searches
    if not search or not search.strip():
        return

    # Identify predefined test cases
    if search in SEARCH_TESTS:
        number, name = SEARCH_TESTS[search]

    # Accept any nonexistent employee search
    elif count == 0 and error is None:
        number = "03"
        name = "Nonexistent Employee"

    # Ignore unrelated searches
    else:
        return

    expected_counts = {
        "02": 1,
        "03": 0,
        "04": 0,
        "05": 10 if mode.lower() == "vulnerable" else 0
    }

    expected_error = (
        number == "04"
        and mode.lower() == "vulnerable"
    )

    if expected_error:
        expected = "SQLite OperationalError"
        passed = error == "OperationalError"

    else:
        expected_count = expected_counts[number]
        expected = f"{expected_count} employees returned"
        passed = error is None and count == expected_count

    actual = (
        f"SQLite {error}"
        if error is not None
        else f"{count} employees returned"
    )

    log_result(
        mode,
        number,
        name,
        search,
        expected,
        actual,
        passed
    )

# End of File
