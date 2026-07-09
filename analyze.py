counts = {"ERROR": 0,"WARNING": 0,"INFO": 0}

with open("app.log", "r") as f:
    for line in f:
        for level in counts:
            if level in line:
                counts[level] += 1

with open("report.txt", "w") as f:
    f.write("====log Analysis Report====\n")
    for level, count in counts.items():
        f.write(f"{level}: {count}\n")

print("Report generated", report.txt)
print(counts)


