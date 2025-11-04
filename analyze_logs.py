import json
from collections import Counter

# Input file
input_file = "raw_logs.jsonl"

# Initialize counters
error_per_service = Counter()
level_count = Counter()
error_messages = Counter()
all_logs = Counter()

# Read the log file line by line
with open(input_file, "r") as f:
    for line in f:
        log = json.loads(line.strip())
        level = log["level"]
        service = log["service"]
        message = log["message"]

        level_count[level] += 1
        all_logs[(service, message, level)] += 1

        if level == "ERROR":
            error_per_service[service] += 1
            error_messages[message] += 1

# Generate report
print("\n LOG ANALYSIS REPORT\n")

print("1 Count of errors per service:")
for service, count in error_per_service.most_common():
    print(f"   {service}: {count}")

print("\n 2 Most common error messages:")
for msg, count in error_messages.most_common(5):
    print(f"   '{msg}' occurred {count} times")

print("\n 3 Count of each log level:")
for lvl, count in level_count.items():
    print(f"   {lvl}: {count}")

print("\n 4 Top 5 most frequent logs:")
for (service, message, level), count in all_logs.most_common(5):
    print(f"   [{level}] {service} - {message} → {count} times")
