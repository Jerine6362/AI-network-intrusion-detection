import csv
import time
import os
from collections import defaultdict

# Log file path
LOG_FILE = "reports/logs/alerts.csv"

# Ensure logging directory exists
os.makedirs("reports/logs", exist_ok=True)

# Create log file with header if not present
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["time", "ip", "alert"])


# Track SYN packets (for scan detection)
syn_counter = defaultdict(int)


def log_alert(ip, alert):
    """
    Writes alert to CSV log file.
    """
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([time.ctime(), ip, alert])


def detect_rule_based(features):
    """
    Simple rule-based intrusion detection.
    Called from packet sniffer.
    """

    src_ip = features.get("src_ip", "unknown")
    packet_len = features.get("packet_len", 0)
    tcp_flags = features.get("tcp_flags", "")

    # 1️⃣ SYN flood / port scan detection
    if tcp_flags == "S":
        syn_counter[src_ip] += 1

        if syn_counter[src_ip] > 20:
            print(f"[ALERT] Possible SYN scan from {src_ip}")
            log_alert(src_ip, "Possible SYN Scan")

    # 2️⃣ Large packet anomaly
    if packet_len > 1500:
        print(f"[ALERT] Large packet from {src_ip}")
        log_alert(src_ip, "Large Packet")

    # 3️⃣ Suspicious port example
    suspicious_ports = [23, 3389, 445]  # Telnet, RDP, SMB

    dst_port = features.get("dst_port")
    if dst_port in suspicious_ports:
        print(f"[ALERT] Suspicious port access from {src_ip}")
        log_alert(src_ip, f"Accessed Port {dst_port}")
