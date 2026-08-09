# Day 9: System Interaction with 'os' and 'sys'
# Objective: Command-line driven directory scanner to hunt for suspicious log/executable files.

import os
import sys

print("🔍 System Security Directory Scanner\n" + "=" * 45)

# 1. Use 'sys' to accept command-line arguments
# sys.argv[0] is the script name. sys.argv[1] is the user's input argument.
if len(sys.argv) < 2:
    print("❌ Error: Missing directory argument!")
    print("Usage: python day09_system_scanner.py <path_to_directory>")
    print("Example: python day09_system_scanner.py .")
    sys.exit(1)  # Exit script with an error code

target_dir = sys.argv[1]

# 2. Use 'os.path' to verify if the directory exists
if not os.path.exists(target_dir):
    print(f"❌ Error: The directory '{target_dir}' does not exist!")
    sys.exit(1)

print(f"📂 Scanning target directory: '{os.path.abspath(target_dir)}'...\n")

# Extensions commonly monitored in SOC investigations
suspicious_extensions = [".log", ".exe", ".sh", ".bat", ".txt"]
found_files = 0

# 3. Use 'os.listdir' to inspect files inside the target folder
for filename in os.listdir(target_dir):
    # Combine directory path and filename cleanly using os.path.join
    full_path = os.path.join(target_dir, filename)
    
    # Check if it's a file (not a folder)
    if os.path.isfile(full_path):
        # Extract file extension
        _, ext = os.path.splitext(filename)
        
        if ext.lower() in suspicious_extensions:
            # Get file size using os.path.getsize (in bytes)
            file_size = os.path.getsize(full_path)
            found_files += 1
            print(f"⚠️  [TARGET FILE DETECTED] {filename} | Extension: {ext} | Size: {file_size} bytes")

print("=" * 45)
print(f"✅ Scan Complete! Total target files located: {found_files}")