# Port Scanning & Nmap — Interview Questions & Answers

### 1. What is an open port?
An open port is a network port (TCP or UDP) on a host where an active application or service is listening and accepting incoming connections or packets.

### 2. How does Nmap perform a TCP SYN scan?
A TCP SYN scan (`-sS`, or "half-open scan") sends a `SYN` packet to each target port:
- If the target replies with **`SYN/ACK`**, the port is **open** (Nmap immediately sends `RST` instead of completing the handshake).
- If the target replies with **`RST`**, the port is **closed**.
- If no response or certain ICMP unreachable errors are received, the port is **filtered**.

### 3. What risks are associated with open ports?
Each open port expands the attack surface. Attackers can exploit vulnerable service versions, misconfigurations, weak credentials, or plaintext protocols (like FTP/Telnet) exposed on those ports.

### 4. Explain the difference between TCP and UDP scanning.
- **TCP scanning** targets connection-oriented services (e.g., HTTP, SSH, SMB) and uses predictable flag responses (`SYN/ACK`, `RST`).
- **UDP scanning** (`-sU`) targets connectionless services (e.g., DNS, SNMP, DHCP); it is generally slower and less deterministic because open UDP ports often send no reply unless given protocol-specific payloads.

### 5. How can open ports be secured?
Disable unused services, apply least-privilege firewall rules, restrict sensitive ports to internal/VPN subnets, enforce encryption (TLS/SSH instead of HTTP/Telnet/FTP), require strong authentication, and keep software patched.

### 6. What is a firewall's role regarding ports?
A firewall filters network traffic by allowing or blocking packets based on rules involving IP addresses, protocols, direction, and port numbers—preventing unauthorized access to open services.

### 7. What is a port scan and why do attackers perform it?
A port scan probes a host or network range to discover active hosts, open ports, and running services. Attackers use it during reconnaissance to find vulnerable entry points, while defenders use it to audit exposure.

### 8. How does Wireshark complement port scanning?
Wireshark captures and displays the actual packets sent and received during a scan (such as `SYN`, `SYN/ACK`, `RST`, and ICMP replies), helping analysts verify firewall behavior, detect stealth scans, and troubleshoot dropped probes.
