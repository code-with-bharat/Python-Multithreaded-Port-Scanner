# port_scanner.py
import argparse
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

COMMON_SERVICES = {
    21: "FTP",
    22: "SSH",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP-Alt",
}


def parse_ports(port_text):
    """Accept ports like '22,80,443' or a range like '1-1024'."""
    ports = set()

    for part in port_text.split(","):
        part = part.strip()

        if "-" in part:
            start, end = map(int, part.split("-", 1))
            if start > end:
                raise ValueError("Range start must be <= range end")
            ports.update(range(start, end + 1))
        else:
            ports.add(int(part))

    if not ports or any(port < 1 or port > 65535 for port in ports):
        raise ValueError("Ports must be between 1 and 65535")

    return sorted(ports)


def scan_port(host, port, timeout):
    """Return the port if a TCP connection succeeds; otherwise return None."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))

            if result == 0:
                return port
    except socket.gaierror:
        raise

    return None


def main():
    parser = argparse.ArgumentParser(description="Authorized TCP port scanner")
    parser.add_argument("host", help="Target hostname or IP address")
    parser.add_argument(
        "--ports",
        default="1-1024",
        help="Ports, e.g. 22,80,443 or range 1-1024 (default: 1-1024)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=0.5,
        help="Connection timeout in seconds (default: 0.5)",
    )
    parser.add_argument(
        "--threads",
        type=int,
        default=50,
        help="Maximum concurrent workers (default: 50)",
    )
    args = parser.parse_args()

    ports = parse_ports(args.ports)
    print(f"Scanning {args.host} on {len(ports)} TCP ports...")

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        jobs = {
            executor.submit(scan_port, args.host, port, args.timeout): port
            for port in ports
        }

        for job in as_completed(jobs):
            port = job.result()
            if port is not None:
                service = COMMON_SERVICES.get(port, "Unknown")
                print(f"Port {port}/tcp is open — {service}")


if __name__ == "__main__":
    main()
