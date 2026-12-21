# Task 1: Scan Your Local Network for Open Ports

## Objective
Discover live devices and open TCP ports on a local network (`192.168.1.0/24`) using **Nmap** (`-sS` TCP SYN scan), evaluate exposed services and security risks, and document findings in text, CSV, and HTML formats.

## Repository Structure
```text
task-1-network-port-scan/
├── README.md
├── INTERVIEW_QA.md
├── scans/
│   ├── nmap_syn_scan.txt
│   └── nmap_scan_report.html
├── reports/
│   ├── port_scan_report.md
│   └── open_ports_summary.csv
├── scripts/
│   ├── run_nmap_scan.sh
│   └── parse_nmap_results.py
└── screenshots/
    ├── 01_nmap_terminal_output.png
    └── 02_open_ports_risk_chart.png
```

## Commands Used
```bash
sudo nmap -sS -sV 192.168.1.0/24 -oN scans/nmap_syn_scan.txt
python3 scripts/parse_nmap_results.py scans/nmap_syn_scan.txt
```

## Summary of Findings
- **4 live hosts** detected on `192.168.1.0/24`
- **12 open TCP ports** identified across router, workstation, and media/NAS host
- **High-priority items:** Plaintext FTP (`21/tcp`), exposed MySQL (`3306/tcp`), and SMB (`445/tcp`)
