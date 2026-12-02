# Failed Login Detector

A beginner-friendly Python cybersecurity project
that analyses login logs and identifies repeated failed
login attempts from IP addresses.

## Features

- Reads login records from a CSV file.
- Counts failed login attempts by IP address.
- Flags IPs with 5 or more failed attempts.
- Displays suspicious activity in the terminal.

## Technologies Used

- Python 3
- CSV
- Kali Linux
- Git and GitHub

## Project Structure

failed-login-detector/
├── analyzer.py
├── sample_logs.csv
└── README.md

## How to Run

1. Open the project directory.
2. Run:

   python3 analyzer.py

## Detection Threshold

An IP address is flagged as suspicious
when it has 5 or more failed login attempts.

## Disclaimer

This is an educational project using fictional
sample data. It does not identify attackers or
block any IP addresses.
