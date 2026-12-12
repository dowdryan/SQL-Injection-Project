
# SQL Injection Project — Evidence Notes

## Project Information

- Project: Exploitation and Prevention of SQL Injection
- Investigator: [Your name]
- Testing date: [Date]
- Environment: Localhost
- Target application: Employee Management Portal
- Database: SQLite
- Framework: Flask

## Scope

Testing is restricted to a locally developed application
containing fictional employee records and user accounts.

No external systems, public websites, or real accounts
are included in the testing scope.

## Finding F-01: SQL Injection

### Vulnerability Information

- Classification: CWE-89
- Affected file: vulnerable.py
- Affected function: search_employees()
- Affected endpoint: /employees
- Affected parameter: search
- Severity: Pending assessment

### Root Cause

User-controlled search input is directly incorporated
into an SQL statement using string interpolation.

### Testing Procedure

1. Launch the application in vulnerable mode.
2. Authenticate using a fictional user account.
3. Establish normal employee search behavior.
4. Evaluate SQL input handling.
5. Record application responses and database query logs.
6. Repeat the tests in secure mode.
7. Compare the observed results.

### Observed Results

[Document actual vulnerable-mode results.]

### Security Impact

[Document demonstrated effects and distinguish them
from potential consequences.]

### Remediation

Replace string interpolation with parameterized SQL
queries using SQLite parameter binding.

### Retesting Results

[Document actual secure-mode results.]

### Evidence References

- Vulnerable application screenshots
- Secure application screenshots
- Source code comparison
- Server logs
- Automated test results

## Limitations

- Testing is restricted to a local application.
- All employee records and user accounts are fictional.
- Authentication is parameterized in both implementations.
- The application is not production-ready.
- Testing does not cover every SQL injection technique.
- Full CSRF protection and HTTPS are not implemented.

## AI Assistance Disclosure

OpenAI ChatGPT was used to assist with project planning,
code development, documentation, and testing procedures.

[Describe your own modifications, verification,
and analysis before submission.]
