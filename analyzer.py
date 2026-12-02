import csv

failed_attempts = {}

with open("sample_logs.csv", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        ip = row["source_ip"]

        if ip not in failed_attempts:
            failed_attempts[ip] = 0

        if row["status"].strip().upper() == "FAILED":
            failed_attempts[ip] += 1


print("\nFAILED LOGIN DETECTOR")
print("-------------------------")

for ip, count in failed_attempts.items():

    if count >= 5:
        status = "SUSPICIOUS"
    else:
        status = "Normal"

    print(f"IP Address: {ip}")
    print(f"Failed Attempts: {count}")
    print(f"Status: {status}")
    print("-------------------------")
