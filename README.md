SQL Injection Project

Project Overview

This project was developed as part of an Ethical Hacking course to demonstrate how SQL injection vulnerabilities can affect web applications and how secure programming practices can prevent them.

The project consists of a simulated Employee Portal developed using Python, Flask, and SQLite. The application contains both a vulnerable and a secure implementation, allowing for a direct comparison between insecure SQL query construction and parameterized queries.

Project Objectives

Demonstrate how SQL injection vulnerabilities occur.

Examine the security risks associated with improperly constructed SQL queries.

Evaluate the effectiveness of parameterized queries.

Compare the behavior of vulnerable and secure implementations.

Apply ethical hacking concepts in a controlled testing environment.

Document testing procedures, observations, and results.

Technologies Used

Technology

Purpose

Python

Application development

Flask

Web application framework

SQLite

Database management

HTML

Webpage structure

CSS

Webpage styling

Git

Version control

GitHub

Source code hosting and documentation

Application Features

Employee login portal

Employee directory

Employee search functionality

SQLite database containing fictional records

Vulnerable and secure operating modes

Session management and logout functionality

Project Structure

File or Directory

Description

app.py

Main Flask application

database.py

Database initialization and configuration

vulnerable.py

Vulnerable SQL query implementation

secure.py

Secure SQL query implementation

employees.db

SQLite database

requirements.txt

Python dependencies

templates/

HTML templates

static/

CSS and static resources

tests/

Security testing files

evidence/

Testing screenshots and supporting evidence

.gitignore

Files excluded from version control

README.md

Project documentation

Installation and Setup

1. Clone the repository

git clone https://github.com/dowdryan/SQL-Injection-Project.git
cd SQL-Injection-Project

2. Create a virtual environment

python3 -m venv venv

3. Activate the virtual environment

Linux:

source venv/bin/activate

Windows:

venv\Scripts\Activate.ps1

4. Install dependencies

pip install -r requirements.txt

5. Initialize the database

python database.py

Running the Application

The application supports two operating modes: vulnerable and secure.

Vulnerable Mode

APP_MODE=vulnerable python app.py

The vulnerable implementation constructs SQL queries using directly supplied user input. This implementation intentionally demonstrates insecure programming practices.

Secure Mode

APP_MODE=secure python app.py

The secure implementation uses parameterized queries to separate SQL instructions from user-supplied data, preventing input from altering the intended query structure.

Once the application is running, navigate to:

http://127.0.0.1:5000

Testing Methodology

Both implementations are evaluated using a consistent set of test cases to compare their behavior under normal and unexpected input conditions.

Testing focuses on:

Normal authentication behavior

Invalid authentication attempts

Employee search functionality

Improper handling of special characters

Resistance to SQL injection

Effectiveness of parameterized queries

Observations and supporting screenshots are recorded throughout the testing process.

Security Comparison

Security Feature

Vulnerable Mode

Secure Mode

Parameterized queries

No

Yes

Direct SQL string construction using user input

Yes

No

Separation of SQL instructions and user input

No

Yes

Resistance to SQL injection

Vulnerable by design

Protected through parameterization

Limitations

This application was designed to demonstrate SQL injection in a simplified environment. It does not represent a production-ready web application or implement every security control required in a real-world environment.

The project primarily focuses on SQL injection vulnerabilities and their prevention through parameterized queries.

Ethical Considerations

All testing is conducted within a locally hosted, authorized environment using fictional employee records. No external websites, organizations, or unauthorized systems are targeted.

The vulnerable implementation is provided strictly for educational purposes and should never be deployed in a production environment or exposed to the public internet.

Author: Ryan Dowd
Ethical Hacking Course Project — December 2026