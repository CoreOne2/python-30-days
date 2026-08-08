# Day 7: Reading & Analyzing Security Logs
# Objective: Read a log file, filter failed authentication attempts, and count total occurrences.

log_file_path = "auth_log.txt"
failed_count = 0
success_count = 0

print("🔍 Starting Security Log Analysis...\n" + "="*40)

# Use 'with open' to safely handle opening and closing the file
with open(log_file_path, "r") as file:
    for line in file:
        # Strip trailing newlines and spaces
        clean_line = line.strip()
        
        # Check for threat indicators
        if "status=FAILED" in clean_line:
            failed_count += 1
            print(f"🚨 ALERT - Failed Attempt: {clean_line}")
        elif "status=SUCCESS" in clean_line:
            success_count += 1

# Print Summary Report
print("="*40)
print(f"📊 Summary Report:")
print(f"   - Successful Logins: {success_count}")
print(f"   - Failed Logins:     {failed_count}")

if failed_count > 0:
    print("⚠️  Warning: Potential unauthorized access attempts detected!")