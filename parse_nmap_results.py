#!/usr/bin/env python3
"""Parse Nmap normal output (.txt) and display open ports summary."""
import re
import sys
from pathlib import Path


def parse_nmap(path: str) -> None:
    text = Path(path).read_text(encoding="utf-8", errors="ignore")
    current_host = None
    open_ports = []

    for line in text.splitlines():
        host_match = re.match(r"Nmap scan report for (.+)", line)
        if host_match:
            current_host = host_match.group(1).strip()
            continue

        port_match = re.match(r"^(\d+)/(tcp|udp)\s+open\s+(\S+)\s*(.*)$", line)
        if port_match and current_host:
            port, proto, service, version = port_match.groups()
            open_ports.append((current_host, f"{port}/{proto}", service, version.strip()))

    print(f"Total open ports found: {len(open_ports)}\n")
    for host, p, svc, ver in open_ports:
        print(f"{host:35} | {p:8} | {svc:14} | {ver}")


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "scans/nmap_syn_scan.txt"
    parse_nmap(target)
