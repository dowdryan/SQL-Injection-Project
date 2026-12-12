import csv
from test_logger import RESULTS_FILE, FIELDS

RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

with RESULTS_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(FIELDS)

print("Test results successfully cleared.")
print(f"File: {RESULTS_FILE}")

# End of File
