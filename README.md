> [!WARNING]
> This application contains intentionally vulnerable SQL
> implementations and was developed strictly for educational
> purposes. It must only be executed in a controlled,
> isolated, and authorized testing environment.
>
> Do not deploy this application on a publicly accessible
> server or use it to store sensitive information.
>
> Although secure mode demonstrates protection against SQL
> injection through parameterized queries, the application
> has not been designed or evaluated for production use.
# SQL Injection Project

## Overview

This project is an educational web application designed to demonstrate SQL injection vulnerabilities, their potential impact, and the effectiveness of secure coding practices.

The application provides an employee authentication and search interface that operates in two interchangeable modes:

- **Vulnerable Mode:** Demonstrates the security risks associated with improperly constructed SQL queries.
- **Secure Mode:** Demonstrates how parameterized SQL queries can prevent SQL injection attacks.

## Project Objectives

- Demonstrate how SQL injection vulnerabilities occur.
- Evaluate the potential impact of SQL injection attacks.
- Compare vulnerable SQL queries with parameterized SQL queries.
- Demonstrate how special characters are handled in both application modes.
- Perform manual and automated security testing.
- Document testing results through application logs and structured CSV files.
- Demonstrate the importance of secure software development practices.

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3 | Application programming |
| Flask | Web application framework |
| SQLite | Database management |
| HTML | Web page structure |
| CSS | Application styling |
| CSV | Structured test result storage |
| Git | Version control |
| GitHub | Repository hosting |

## Project Structure

```text
SQL-Injection-Project/
├── app.py
├── database.py
├── vulnerable.py
├── secure.py
├── test_logger.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
├── static/
├── tests/
│   └── test_security.py
└── evidence/
    ├── logs/
    │   ├── vulnerable.log
    │   └── secure.log
    └── results/
        ├── automated_test_results.txt
        ├── evidence_notes.md
        ├── security_test_results.txt
        └── test_results.csv
```

## Core Application Files

| File | Description |
|------|-------------|
| `app.py` | Main Flask application responsible for routing, session management, and application mode selection. |
| `database.py` | Initializes and manages the SQLite database. |
| `vulnerable.py` | Contains intentionally vulnerable SQL query implementations. |
| `secure.py` | Contains secure SQL query implementations using parameterized queries. |
| `test_logger.py` | Records application testing results in a structured CSV file. |
| `requirements.txt` | Lists the Python dependencies required to run the application. |
| `test_security.py` | Contains automated security and functionality tests. |
| `.gitignore` | Prevents unnecessary local files from being committed to the repository. |

## Prerequisites

Before installing the application, ensure the following are installed:

- Python 3
- pip
- Git
- Python virtual environment support

The commands provided in this documentation are intended for Ubuntu or other Linux-based operating systems.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/dowdryan/SQL-Injection-Project.git
```

### 2. Navigate to the Project Directory

```bash
cd SQL-Injection-Project
```

### 3. Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4. Activate the Virtual Environment

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

The application supports two modes, which are selected using the `APP_MODE` environment variable.

### Vulnerable Mode

```bash
APP_MODE=vulnerable python3 app.py
```

### Secure Mode

```bash
APP_MODE=secure python3 app.py
```

### Default Mode

If no application mode is specified, the application defaults to secure mode.

```bash
python3 app.py
```

### Accessing the Application

Open a web browser and navigate to the local address displayed in the terminal:

```text
http://127.0.0.1:5000
```

To stop the application, press `Ctrl+C` inside the terminal.

The application must be stopped before switching between vulnerable and secure modes.

## How the Application Works

1. The user starts the application in either vulnerable or secure mode.
2. Flask initializes the application and its database.
3. The user accesses the login interface.
4. The submitted credentials are processed by the selected SQL implementation.
5. Upon successful authentication, the user is redirected to the employee directory.
6. The user can search for employee records.
7. Search inputs are processed using either vulnerable or secure SQL queries.
8. Supported testing results are automatically recorded in `test_results.csv`.

## Vulnerable vs. Secure Mode

### Vulnerable Mode

The vulnerable implementation directly incorporates user-supplied input into SQL query strings.

This approach allows certain user inputs to interfere with the structure and intended logic of a SQL query.

Potential consequences include:

- Authentication bypass
- Unintended disclosure of database records
- SQL syntax errors
- Manipulation of query logic

### Secure Mode

The secure implementation uses parameterized SQL queries to separate SQL instructions from user-supplied input.

User input is treated as data rather than executable SQL syntax.

This implementation helps prevent:

- SQL injection-based authentication bypass
- SQL query manipulation
- Unintended disclosure through SQL injection
- SQL syntax errors caused by special characters

## Security Testing

The application can be evaluated through both manual and automated testing.

Manual testing is conducted through the application's login and employee search interfaces, while automated testing is performed using the Python test suite.

### Employee Search Tests

| Test | Input | Vulnerable Mode | Secure Mode |
|------|-------|-----------------|-------------|
| Valid Employee Search | `John` | Matching records returned | Matching records returned |
| Nonexistent Employee | `Unknown` | No matching records | No matching records |
| Special Character | `O'Connor` | SQL syntax error / HTTP 500 | Input processed safely |
| SQL Injection | `' OR '1'='1` | Potential query manipulation | Input treated as a literal value |

The outcomes listed above represent expected application behavior. Actual results are documented in the evidence directory.

### Special Character Testing

Entering a legitimate employee name containing an apostrophe, such as `O'Connor`, demonstrates an additional problem associated with improperly constructed SQL queries.

In vulnerable mode, the apostrophe can interfere with SQL string delimiters and produce a syntax error, resulting in an HTTP 500 Internal Server Error.

In secure mode, parameterized queries allow the apostrophe to be processed as part of the input without interfering with the SQL query.

### Employee Data Access

The employee directory is designed to allow authenticated users to search for employee records.

An authenticated user viewing another employee's directory information does not necessarily indicate a security vulnerability.

SQL injection testing instead evaluates whether user input can manipulate the intended behavior of the underlying SQL query.

## Evidence Collection

The project includes an evidence directory containing application logs, manual testing results, automated testing results, and supporting documentation.

If the evidence directories do not already exist, create them using:

```bash
mkdir -p evidence/logs evidence/results
```

### Vulnerable Mode Logging

To start the vulnerable application while recording terminal output:

```bash
APP_MODE=vulnerable PYTHONUNBUFFERED=1 python3 app.py 2>&1 | tee evidence/logs/vulnerable.log
```

### Secure Mode Logging

To start the secure application while recording terminal output:

```bash
APP_MODE=secure PYTHONUNBUFFERED=1 python3 app.py 2>&1 | tee evidence/logs/secure.log
```

The `tee` command displays application output in the terminal while simultaneously recording it in the corresponding log file.

By default, these commands overwrite the previous log contents. To append new output to an existing log file, use `tee -a`.

## Manual Test Result Logging

The application uses `test_logger.py` to automatically record supported authentication and employee search tests.

Results are stored in:

```text
evidence/results/test_results.csv
```

The CSV file contains the following fields:

| Field | Description |
|-------|-------------|
| Test ID | Identifier assigned to the test. |
| Mode | Application mode used during testing. |
| Test Name | Name or category of the test. |
| Input | Input submitted to the application. |
| Expected Result | Anticipated outcome of the test. |
| Actual Result | Observed outcome of the test. |
| Status | Indicates whether the test passed or failed. |
| Evidence | Reference to supporting evidence. |

### Generating Test Results

1. Start the application in vulnerable mode.
2. Access the application through a web browser.
3. Perform the authentication and employee search tests.
4. Stop the vulnerable application.
5. Start the application in secure mode.
6. Repeat the same testing procedures.
7. Review the generated CSV file.

Test results are automatically recorded as supported tests are performed. No separate command is required to manually populate the CSV file.

### Viewing Test Results

```bash
cat evidence/results/test_results.csv
```

### Clearing Previous Test Results

To begin a new testing session, stop the application and execute:

```bash
truncate -s 0 evidence/results/test_results.csv
```

The CSV header and subsequent test results will be generated automatically when supported tests are performed again.

Do not clear the CSV file between vulnerable and secure testing if both sets of results are intended to be stored together.

Preserve any existing evidence before clearing the file.

## Automated Security Testing

Automated security testing evaluates application functionality and the effectiveness of the secure SQL implementation.

### Running Automated Tests

For a test suite using Python's `unittest` framework:

```bash
python3 -m unittest discover -s tests -v
```

### Recording Automated Test Results

```bash
python3 -m unittest discover -s tests -v 2>&1 | tee evidence/results/automated_test_results.txt
```

If the test suite uses `pytest` instead, execute the following command with `pytest` installed:

```bash
python3 -m pytest tests/test_security.py -v 2>&1 | tee evidence/results/automated_test_results.txt
```

Use the testing framework corresponding to the implementation in `tests/test_security.py`.

### Viewing Automated Test Results

```bash
cat evidence/results/automated_test_results.txt
```

## Evidence Files

| File | Description |
|------|-------------|
| `vulnerable.log` | Application output recorded during vulnerable mode testing. |
| `secure.log` | Application output recorded during secure mode testing. |
| `test_results.csv` | Structured results generated through manual application testing. |
| `automated_test_results.txt` | Results generated by the automated security test suite. |
| `security_test_results.txt` | Additional security testing documentation and results. |
| `evidence_notes.md` | Supporting observations and evidence documentation. |

## Resetting Evidence Files

To clear the generated logs and testing results before conducting a new demonstration, stop the application and execute:

```bash
truncate -s 0 evidence/logs/vulnerable.log
truncate -s 0 evidence/logs/secure.log
truncate -s 0 evidence/results/test_results.csv
truncate -s 0 evidence/results/automated_test_results.txt
```

These commands remove the contents of the files without deleting the files themselves.

Any evidence that must be retained should be backed up before executing these commands.

## Security Countermeasures

The secure implementation demonstrates several important secure development practices:

- Parameterized SQL queries
- Separation of SQL instructions from user input
- Session-based authentication
- Restricted session cookie access through the HttpOnly attribute
- SameSite cookie restrictions
- Secure application mode enabled by default

These countermeasures demonstrate how secure coding practices can reduce the likelihood of successful SQL injection attacks.

## Project Limitations

This application was developed as a controlled educational demonstration rather than a production-ready employee management system.

Project limitations include:

- Use of a small SQLite database containing demonstration data.
- Limited application functionality.
- A limited selection of security testing scenarios.
- Primary focus on SQL injection vulnerabilities.
- Lack of comprehensive production-level security controls.
- No guarantee of protection against unrelated web application vulnerabilities.

Additional authentication, authorization, monitoring, and deployment security controls would be required before implementing a similar application in a production environment.

## Ethical Considerations

This project was developed strictly for educational purposes within the scope of an Ethical Hacking course.

All security testing should be performed within an owned or explicitly authorized environment using demonstration data.

The vulnerable implementation is intentionally insecure and should never be exposed to public networks or used to store real employee information.

The techniques demonstrated in this project should not be used against unauthorized systems, applications, or organizations.
