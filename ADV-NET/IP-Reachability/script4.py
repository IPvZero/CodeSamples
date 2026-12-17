"""Linux ping lesson for small lab subnets."""

import ipaddress
import subprocess
from concurrent.futures import ThreadPoolExecutor


def lab_hosts(value):
    network = ipaddress.IPv4Network(value)
    if network.num_addresses > 256:
        raise ValueError("Choose a lab subnet of /24 or smaller")
    return [str(ip) for ip in network.hosts()]


def probe(ip):
    try:
        result = subprocess.run(
            ["ping", "-c", "4", "-i", "0.2", ip], capture_output=True, timeout=15
        )
    except (OSError, subprocess.TimeoutExpired):
        return "error"
    return {0: "replied", 1: "no replies"}.get(result.returncode, "error")


def main():
    from rich.console import Console
    from rich.table import Table

    try:
        hosts = lab_hosts(input("IPv4 lab subnet: "))
    except ValueError as error:
        raise SystemExit(str(error)) from error
    table = Table("Host", "Ping result")
    with ThreadPoolExecutor(max_workers=8) as pool:
        for ip, status in zip(hosts, pool.map(probe, hosts)):
            table.add_row(ip, status)
    Console().print(table)


if __name__ == "__main__":
    main()
