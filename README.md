
# SecureLog - Authentication Log Analyzer

## Project Overview
SecureLog is a Python-based authentication log analyzer developed to monitor and analyze login activities. It identifies successful and failed login attempts, extracts important information, and detects potentially suspicious users.

## Key Features
- Extracts timestamps, usernames, IP addresses, and login statuses using Regular Expressions.
- Counts successful and failed login attempts.
- Detects malformed log entries.
- Tracks failed login attempts for each user.
- Identifies suspicious users with 3 or more failed login attempts.
- Handles missing log files with proper error messages.

## Technologies Used
- Python 3
- Regular Expressions (Regex)
- Dictionaries and Lists
- File Handling
- Visual Studio Code

## Project Structure

```text
SecureLog-Analyzer/
│
├── logentry.py
├── sample_auth.log
├── README.md
└── screenshots/
    ├── 01-analysis-summary.png
    ├── 02-login-records.png
    ├── 03-failed-attempts.png
    ├── 04-suspicious-users.png
    └── 05-file-error-handling.png
```

## How to Run
1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Make sure `sample_auth.log` is in the same folder as `logentry.py`.
5. Run the following command:

```bash
python logentry.py
```

## Security Analysis
The analyzer processes authentication records and generates a summary containing:
- Total log lines
- Valid login records
- Successful login attempts
- Failed login attempts
- Malformed entries
- Suspicious users

## Legal and Ethical Notice

Scanning or attacking systems that you do not own
or do not have explicit permission to test is illegal.

This project uses only generated sample authentication
logs with fictional usernames and private IP addresses.
It is developed strictly for educational purposes.

## Author
Cybersecurity Internship Project
