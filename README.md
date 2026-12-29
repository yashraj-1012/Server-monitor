# Server Monitor

A lightweight Python and Bash utility that reads an application log, counts entries by severity, and writes a summary report.

## What it does

- Reads log entries from app.log.
- Counts occurrences of the uppercase labels ERROR, WARNING, and INFO.
- Writes the counts to report.txt.
- Prints the generated report summary in the terminal.

## Tech stack

- Python 3
- Bash
- Linux command-line tools

## Project structure

~~~text
Server-monitor/
├── analyze.py
├── app.log
├── run_monitor.sh
└── README.md
~~~

## Run locally

Requirements: Python 3 and Bash.

~~~bash
git clone https://github.com/yashraj-1012/Server-monitor.git
cd Server-monitor
chmod +x run_monitor.sh
./run_monitor.sh
~~~

The script reads app.log from the project directory and creates report.txt.

You can also run the Python script directly:

~~~bash
python3 analyze.py
~~~

## Example input

~~~text
INFO: server started
ERROR: disk full
INFO: request completed
WARNING: high memory usage
ERROR: request failed
~~~

## Example report

~~~text
==== Log Analysis Report ====
ERROR: 2
WARNING: 1
INFO: 2
~~~

## Current scope

This is a small learning project. It currently counts matching severity labels in a single local file. It does not yet support configurable log paths, date filtering, structured log formats, or continuous monitoring.

## Possible next improvements

- Accept a log-file path as a command-line argument.
- Add timestamps and summary metadata to the report.
- Handle missing or unreadable log files gracefully.
- Add tests for parsing and counting.
- Support additional log levels.

---

**Author:** Yashraj Maddi  
[GitHub](https://github.com/yashraj-1012) · [LinkedIn](https://www.linkedin.com/in/yashraj-maddi00/)
