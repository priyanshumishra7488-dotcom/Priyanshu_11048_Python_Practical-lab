# Name: Priyanshu Mishra | ERP: 11048 | Unit: 4 | Question: 4.1
from collections import Counter
from datetime import datetime
import re

sample = [
"2026-12-01 09:00:00 INFO Server started successfully",
"2026-12-01 09:05:00 WARNING High memory usage",
"2026-12-01 09:10:00 ERROR Database connection failed",
"2026-12-01 09:15:00 INFO User login successful",
"2026-12-01 09:20:00 INFO Request processed",
"2026-12-01 09:25:00 WARNING Slow response time",
"2026-12-01 09:30:00 ERROR File not found",
"2026-12-01 09:35:00 INFO Backup completed",
"2026-12-01 09:40:00 INFO User logout successful",
"2026-12-01 09:45:00 WARNING Disk space low",
"2026-12-01 09:50:00 ERROR Service unavailable",
"2026-12-01 09:55:00 INFO Server running",
"2026-12-01 10:00:00 INFO Request processed",
"2026-12-01 10:05:00 WARNING CPU usage high",
"2026-12-01 10:10:00 ERROR Network timeout",
"2026-12-01 10:15:00 INFO Backup completed",
"2026-12-01 10:20:00 INFO User login successful",
"2026-12-01 10:25:00 WARNING Slow response time",
"2026-12-01 10:30:00 ERROR Database connection failed",
"2026-12-01 10:35:00 INFO Server stopped"
]

with open("server.log", "w") as f:
    f.write("\n".join(sample))

with open("server.log", "r") as f:
    lines = f.readlines()

counts = Counter()
words = []
for line in lines:
    for level in ("INFO", "WARNING", "ERROR"):
        if level in line:
            counts[level] += 1
    words.extend(re.findall(r"[A-Za-z]+", line.lower()))

report = [
    "SERVER LOG REPORT",
    "Total lines: " + str(len(lines)),
    "Total words: " + str(len(words)),
    "Total characters: " + str(sum(len(line) for line in lines)),
    "Severity counts: " + str(dict(counts)),
    "Top 5 words: " + str(Counter(words).most_common(5))
]
with open("report.txt", "w") as f:
    f.write("\n".join(report))
with open("audit.txt", "a") as f:
    f.write("Executed: " + datetime.now().isoformat() + "\n")
print("\n".join(report))
print("Created server.log, report.txt and audit.txt")
