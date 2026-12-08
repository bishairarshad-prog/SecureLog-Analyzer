
import re

log_pattern = (
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} "
    r"\d{2}:\d{2}:\d{2}) \| "
    r"username=(?P<username>[A-Za-z0-9_.-]+) \| "
    r"ip=(?P<ip>\d{1,3}(?:\.\d{1,3}){3}) \| "
    r"status=(?P<status>SUCCESS|FAILED)$"
)

# Store parsed login records
logs = []

# Counters
total_lines = 0
successful_logins = 0
failed_logins = 0
malformed_lines = 0
failed_attempts = {}
suspicious_users = []

print("=" * 50)
print("       SECURELOG - AUTHENTICATION ANALYZER")
print("=" * 50)

# Read and analyze the log file
try:
    with open("sample_auth.log", "r", encoding="utf-8") as file:

        for line in file:
            total_lines += 1
            line = line.strip()

            match = re.match(log_pattern, line)

            if match:
                record = match.groupdict()
                logs.append(record)

                if record["status"] == "SUCCESS":
                    successful_logins += 1

                elif record["status"] == "FAILED":
                    failed_logins += 1
                    failed_attempts[record["username"]] = failed_attempts.get(record["username"], 0) + 1

                    if failed_attempts[record["username"]] >= 3:
                        if record["username"] not in suspicious_users:
                            suspicious_users.append(record["username"])

            else:
                malformed_lines += 1

    # Display analysis summary
    print("\n" + "=" * 50)
    print("             ANALYSIS SUMMARY")
    print("=" * 50)

    print(f"Total log lines       : {total_lines}")
    print(f"Valid login records   : {len(logs)}")
    print(f"Successful logins     : {successful_logins}")
    print(f"Failed logins         : {failed_logins}")
    print(f"Malformed lines       : {malformed_lines}")

    print("=" * 50)
    print("\nEXTRACTED LOGIN RECORDS")
    print("-" * 50)

    for record in logs:
        print(
            f"Time: {record['timestamp']} | "
            f"User: {record['username']} | "
            f"IP: {record['ip']} | "
            f"Status: {record['status']}"
        )

    print("\nFAILED LOGIN ATTEMPTS")
    print("-" * 50)

    for username, count in failed_attempts.items():
        print(f"User: {username} | Failed Attempts: {count}")

    print("\nSUSPICIOUS USERS")
    print("-" * 50)

    if suspicious_users:
        for username in suspicious_users:
            print(f"WARNING: {username} has 3 or more failed login attempts!")
    else:
        print("No suspicious users detected.")

except FileNotFoundError:
    print("ERROR: sample_auth.log file not found!")
    print("Please make sure the log file is in the project folder.")
