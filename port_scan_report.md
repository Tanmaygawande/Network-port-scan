# Local Network Port Scan Report — Task 1

## 1. Objective & Scope
Performed a **TCP SYN scan** (`nmap -sS`) across the local subnet `192.168.1.0/24` to identify live hosts, discover open TCP ports, map running services, and assess potential security exposure.

## 2. Hosts Discovered
- **Total Scanned:** 256 IP addresses
- **Hosts Up:** 4 (`192.168.1.1`, `192.168.1.15`, `192.168.1.22`, `192.168.1.34`)
- **Open TCP Ports Found:** 12 across 3 responsive hosts (1 mobile host filtered all ports)

## 3. Risk Assessment & Common Services
- **High Risk:**
  - **Port 21 (FTP) on `192.168.1.22`:** Transmits credentials and files in plaintext; should be replaced with SFTP/SSH.
  - **Port 3306 (MySQL) on `192.168.1.22`:** Database port exposed to LAN; should be bound to `127.0.0.1` or firewalled to app servers only.
  - **Port 445 (SMB) on `192.168.1.15` & `192.168.1.22`:** Frequent target for lateral movement and ransomware; enforce SMB signing and restrict access.
- **Medium Risk:**
  - **Port 22 (SSH) & Port 80 (HTTP):** Use key-based SSH authentication, restrict admin access, and redirect HTTP management interfaces to HTTPS (443).
  - **Ports 135 / 139 (RPC / NetBIOS):** Disable if legacy Windows sharing is unnecessary and block via firewall on untrusted networks.
- **Low Risk:**
  - **Port 53 (DNS) & Port 443 (HTTPS):** Expected for a local gateway router; keep firmware updated.

## 4. Recommended Next Steps
1. Close or disable unnecessary services (FTP, NetBIOS, exposed MySQL).
2. Enable host-based firewalls (`Windows Defender Firewall` / `UFW`) with default-deny inbound policies.
3. Keep all discovered services (`OpenSSH`, `nginx`, `lighttpd`, `Samba`, `MySQL`) patched to current versions.
