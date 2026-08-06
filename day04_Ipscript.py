import ipaddress
import sys

def check_ip(ip_str: str) -> None:
    try:
        # Create an IPv4Address or IPv6Address object
        ip = ipaddress.ip_address(ip_str.strip())
        
        # Core checks
        if ip.is_private:
            ip_type = "Private"
        elif ip.is_global:
            ip_type = "Public (Global)"
        elif ip.is_loopback:
            ip_type = "Loopback (e.g., 127.0.0.1 or ::1)"
        elif ip.is_link_local:
            ip_type = "Link-Local (e.g., 169.254.x.x)"
        elif ip.is_reserved:
            ip_type = "Reserved"
        elif ip.is_multicast:
            ip_type = "Multicast"
        else:
            ip_type = "Special/Unknown"

        print(f"IP Address: {ip}")
        print(f"Version:    IPv{ip.version}")
        print(f"Type:       {ip_type}")

    except ValueError:
        print(f"Error: '{ip_str}' is not a valid IPv4 or IPv6 address.", file=sys.stderr)

if __name__ == "__main__":
    # If passed as command-line argument: python check_ip.py 192.168.1.1
    if len(sys.argv) > 1:
        check_ip(sys.argv[1])
    else:
        # Prompt user interactively
        user_input = input("Enter an IP address: ")
        check_ip(user_input)