def is_valid_ip(ip):
    parts = ip.split(".")
    if len(parts) == 4 and all(p.isdigit() and 0 <= int(p) <= 255 for p in parts):
        return True
    return False

print(is_valid_ip("192.168.1.1"))  # True
print(is_valid_ip("999.1.1.1"))    # False