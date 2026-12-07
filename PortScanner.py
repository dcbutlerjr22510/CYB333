import socket
import sys
from datetime import datetime

# Explicitly restrict scanning to authorized targets only
AUTHORIZED_TARGETS = {"127.0.0.1", "localhost", "scanme.nmap.org"}


def scan_ports(target_host, start_port, end_port):
    # Enforce security and legal scope
    if target_host.lower() not in AUTHORIZED_TARGETS:
        print(f"[SECURITY ERROR] '{target_host}' is not an authorized target.")
        print(f"Allowed targets: {', '.join(AUTHORIZED_TARGETS)}")
        return

    try:
        # Resolve hostname to an IPv4 address
        target_ip = socket.gethostbyname(target_host)
    except socket.gaierror:
        print(f"[ERROR] Hostname '{target_host}' could not be resolved.")
        return

    print("-" * 50)
    print(f"Scanning Target: {target_host} ({target_ip})")
    print(f"Port Range:      {start_port} - {end_port}")
    print(f"Time Started:    {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("-" * 50)

    open_ports = []

    try:
        for port in range(start_port, end_port + 1):
            # Create a new TCP socket for each port check
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                # Set a short timeout (0.5s) to avoid hanging on filtered ports
                sock.settimeout(0.5)

                # connect_ex returns 0 if the connection succeeds (port is open)
                result = sock.connect_ex((target_ip, port))
                if result == 0:
                    try:
                        # Attempt to identify the standard service name (e.g., http, ssh)
                        service = socket.getservbyport(port, "tcp")
                    except OSError:
                        service = "unknown"

                    print(f"[OPEN] Port {port:<5} ({service})")
                    open_ports.append(port)

    except KeyboardInterrupt:
        print("\n[ABORTED] Scan interrupted by user.")
        sys.exit()
    except socket.error as e:
        print(f"\n[ERROR] Socket error during scan: {e}")
        sys.exit()

    print("-" * 50)
    print(f"Scan complete. Found {len(open_ports)} open port(s).")
    print("-" * 50)


def get_valid_port(prompt):
    while True:
        try:
            port = int(input(prompt))
            if 1 <= port <= 65535:
                return port
            print("Please enter a valid port number between 1 and 65535.")
        except ValueError:
            print("Invalid input. Please enter a numeric port.")


if __name__ == "__main__":
    print("=== Authorized Python Port Scanner ===")
    target = input("Enter target host (localhost or scanme.nmap.org): ").strip()

    # Check authorization right away
    if target.lower() not in AUTHORIZED_TARGETS:
        print(f"[SECURITY ERROR] '{target}' is not an authorized target.")
        print(f"Allowed targets: {', '.join(AUTHORIZED_TARGETS)}")
    else:
        start = get_valid_port("Enter starting port (e.g., 20): ")
        end = get_valid_port("Enter ending port (e.g., 100): ")

        if start > end:
            print("[ERROR] Starting port cannot be greater than ending port.")
        else:
            scan_ports(target, start, end)
