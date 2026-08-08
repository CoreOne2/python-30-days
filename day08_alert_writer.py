# Day 8: File Handling II - Writing & Appending Security Alerts
# Objective: Read a raw log file, filter suspicious entries, and log them into a dedicated 'alerts.txt' file.

source_log = "auth_log.txt"
alert_log = "alerts.txt"

alert_count = 0

print("🔍 Scanning logs and writing alerts...\n" + "=" * 40)

# Open the source log to READ ('r') and the alert log to APPEND ('a')
with open(source_log, "r") as src, open(alert_log, "a") as out:
    for line in src:
        clean_line = line.strip()
        
        # Threat Condition: Flag any failed login attempts
        if "status=FAILED" in clean_line:
            alert_count += 1
            # Write line to file (add \n for a new line)
            out.write(f"[FLAGGED] {clean_line}\n")
            print(f"➕ Logged alert: {clean_line}")

print("=" * 40)
print(f"✅ Finished! Total alerts appended to '{alert_log}': {alert_count}")