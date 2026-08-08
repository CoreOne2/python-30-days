import ipaddress

def validate_and_classify_ip(ip_str):
    """
    Validates an IP address and checks if it is private or public.
    """
    try:
        # ipaddress.ip_address throws a ValueError if the IP format is invalid
        ip_obj = ipaddress.ip_address(ip_str)
        
        if ip_obj.is_private:
            return f"✅ Valid IP: {ip_str} (Internal/Private Network)"
        else:
            return f"🌐 Valid IP: {ip_str} (Public Network)"
            
    except ValueError:
        return f"❌ Invalid IP Address format: '{ip_str}'"


# Testing our function with sample inputs
test_ips = [
    "192.168.1.1",       # Valid Private IPv4
    "8.8.8.8",           # Valid Public IPv4
    "999.500.1.1",       # Invalid Octet Range
    "10.0.0.1",          # Valid Private IPv4
    "192.168.1.256",     # Invalid Octet
    "invalid_ip_string"  # Bad format
]

print("🔍 IP Validation & Classification Results:\n" + "="*45)
for ip in test_ips:
    result = validate_and_classify_ip(ip)
    print(result)