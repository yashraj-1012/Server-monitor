#!/bin/bash

echo "Starting Server monitor..."
python3 analyze.py
echo "Done! Check report.txt fro results"
cat report.txt
