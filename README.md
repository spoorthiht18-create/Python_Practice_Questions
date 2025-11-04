1.	You are given a raw log file which contains messages in JSON format.
Example:  {“timestamp”: “2025-10-13 20:05:05”, “level”: “ERROR”, “message”: “DB failed to connect”, “service”: “UserService”}
The log file could be very large also in GBs.
Please create a report which contains with the following
•	Count of errors per service
•	Most common error messages
•	Count of each log levels
•	Most 5 occurred logs with their count
