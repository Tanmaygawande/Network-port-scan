#!/usr/bin/env bash
# Task 1: Local Network TCP SYN Port Scan using Nmap
set -e

SUBNET="${1:-192.168.1.0/24}"
OUT_DIR="scans"
mkdir -p "${OUT_DIR}"

echo "=== Running Nmap TCP SYN Scan on ${SUBNET} ==="
sudo nmap -sS -sV "${SUBNET}" -oN "${OUT_DIR}/nmap_syn_scan.txt"

echo "=== Scan Complete ==="
echo "Results saved to ${OUT_DIR}/nmap_syn_scan.txt"
