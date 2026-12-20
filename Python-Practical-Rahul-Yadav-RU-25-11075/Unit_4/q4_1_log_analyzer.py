# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 4
# Question: 4.1

"""Multi-File Log Analyzer & Report Generator"""
import re
from collections import Counter
from datetime import datetime

LOG_LINES = [
    "2026-12-01 08:00:01 INFO Server started on port 8080",
    "2026-12-01 08:01:15 INFO User login successful for user admin",
    "2026-12-01 08:03:42 WARNING Disk usage at 85 percent",
    "2026-12-01 08:05:10 INFO Request processed in 120 ms",
    "2026-12-01 08:07:55 ERROR Database connection failed",
    "2026-12-01 08:08:30 INFO Retrying database connection",
    "2026-12-01 08:08:35 INFO Database connection restored",
    "2026-12-01 08:12:00 WARNING Memory usage high at 78 percent",
    "2026-12-01 08:15:21 INFO User logout successful for user admin",
    "2026-12-01 08:20:44 ERROR Timeout while calling payment service",
    "2026-12-01 08:21:00 INFO Retrying payment service call",
    "2026-12-01 08:21:05 INFO Payment service call successful",
    "2026-12-01 08:30:10 WARNING Slow response detected in request handler",
    "2026-12-01 08:35:50 INFO Cache cleared successfully",
    "2026-12-01 08:40:12 INFO User login successful for user guest",
    "2026-12-01 08:45:33 ERROR File not found uploads report pdf",
    "2026-12-01 08:50:01 INFO Request processed in 95 ms",
    "2026-12-01 08:55:19 WARNING Disk usage at 90 percent",
    "2026-12-01 09:00:00 INFO Scheduled backup started",
    "2026-12-01 09:10:27 INFO Scheduled backup completed successfully",
    "2026-12-01 09:15:42 ERROR Unauthorized access attempt blocked",
    "2026-12-01 09:20:00 INFO Server heartbeat OK",
]
STOP = {"the", "for", "at", "in", "on", "to", "of", "a", "and", "while"}


def main():
    # 1. write mode: generate the log
    with open("server.log", "w") as f:
        f.write("\n".join(LOG_LINES) + "\n")

    # 2. read mode: analyse
    with open("server.log", "r") as f:
        lines = f.readlines()
    text = "".join(lines)
    levels = Counter()
    words = []
    for line in lines:
        parts = line.split(maxsplit=3)
        levels[parts[2]] += 1
        words += [w.lower() for w in re.findall(r"[A-Za-z]+", parts[3])]
    top5 = Counter(w for w in words if w not in STOP).most_common(5)

    # 3. write the report
    with open("report.txt", "w") as r:
        r.write("SERVER LOG ANALYSIS REPORT\n" + "=" * 30 + "\n")
        r.write(f"Total lines      : {len(lines)}\n")
        r.write(f"Total words      : {len(text.split())}\n")
        r.write(f"Total characters : {len(text)}\n\nSeverity counts:\n")
        for lvl in ("INFO", "WARNING", "ERROR"):
            r.write(f"  {lvl:<8}: {levels[lvl]}\n")
        r.write("\nTop 5 frequent words (stop-words excluded):\n")
        for i, (w, c) in enumerate(top5, 1):
            r.write(f"  {i}. {w:<12} {c}\n")

    # 4. append mode: audit trail
    with open("audit.txt", "a") as a:
        a.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

    with open("report.txt") as r:
        print(r.read())
    print("Files created: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()
