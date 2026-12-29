counts = {"ERROR": 0, "WARNING": 0, "INFO": 0}

with open("app.log", "r", encoding="utf-8") as log_file:
    for line in log_file:
        for level in counts:
            if level in line:
                counts[level] += 1

with open("report.txt", "w", encoding="utf-8") as report_file:
    report_file.write("==== Log Analysis Report ====\n")
    for level, count in counts.items():
        report_file.write(f"{level}: {count}\n")

print("Report generated: report.txt")
print(counts)
