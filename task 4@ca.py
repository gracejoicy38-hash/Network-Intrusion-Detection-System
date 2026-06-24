# Network Intrusion Detection System (NIDS)
from collections import Counter
# Sample network traffic
traffic = [
    "192.168.1.10",
    "192.168.1.100",
    "10.0.0.20",
    "10.0.0.50",
    "172.16.0.25",
    "192.168.1.100",
    "10.0.0.50",
    "192.168.1.15"
]
# Blacklisted IPs
blacklist = [
    "192.168.1.100",
    "10.0.0.50",
    "172.16.0.25"
]
print("\n===== NETWORK INTRUSION DETECTION SYSTEM =====\n")
alerts = []
for ip in traffic:
    print("Monitoring:", ip)
    if ip in blacklist:
        print("ALERT! Suspicious activity detected from", ip)
        print("Response Action: IP Blocked\n")
        alerts.append(ip)
    else:
        print("Status: Safe\n")
# Save alerts to file
with open("alerts.txt", "w") as file:
    for ip in alerts:
        file.write(f"Intrusion detected from {ip}\n")
print("Monitoring Completed!")
print("Alert log saved as alerts.txt")
# Simple attack summary
if alerts:
    print("\n===== ATTACK SUMMARY =====")
    counts = Counter(alerts)
    for ip, count in counts.items():
        print(f"{ip} --> {count} attack(s)")
else:
    print("\nNo intrusions detected.")