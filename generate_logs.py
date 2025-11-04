import json
import random
from datetime import datetime, timedelta

# Possible values for log fields
services = ["UserService", "AuthService", "PaymentService", "InventoryService", "NotificationService"]
levels = ["INFO", "WARN", "ERROR", "DEBUG"]
messages = [
    "User logged in successfully",
    "DB failed to connect",
    "Timeout while calling API",
    "Invalid user token",
    "Payment processed successfully",
    "Email notification sent",
    "Cache miss for key: user_123",
    "Low inventory alert",
    "User registration completed",
    "Order dispatched"
]

# Output log file name
output_file = "raw_logs.jsonl"

# Generate 1000 logs
num_logs = 1000
start_time = datetime(2025, 10, 13, 20, 0, 0)

with open(output_file, "w") as f:
    for i in range(num_logs):
        log = {
            "timestamp": (start_time + timedelta(seconds=i)).strftime("%Y-%m-%d %H:%M:%S"),
            "level": random.choices(levels, weights=[60, 20, 15, 5])[0],
            "message": random.choice(messages),
            "service": random.choice(services)
        }
        f.write(json.dumps(log) + "\n")

print(f" yes Generated {num_logs} log entries in {output_file}")
