#!/usr/bin/env python3
# Robot Tech Solutions - Network Scanner
# Built by Olan Tony

import socket
import os
from datetime import datetime

def banner():
    print("=" * 45)
    print("  ROBOT TECH SOLUTIONS - NETWORK SCANNER")
    print("  Built by Olan Tony")
    print("=" * 45)

def scan_network(network):
    print("\n[*] Scanning network:", network)
    print("[*] Started:", datetime.now())
    print("-" * 45)
    
    active_hosts = []
    
    # Scan all IPs from 1 to 254
    for i in range(1, 255):
        ip = network + str(i)
        
        # Ping each IP
        response = os.system("ping -c 1 -W 1 " + ip + " > /dev/null 2>&1")
        
        if response == 0:
            print("[+] Host is UP:", ip)
            active_hosts.append(ip)
    
    print("-" * 45)
    print("[*] Scan complete!")
    print("[*] Active hosts found:", len(active_hosts))
    print("[*] Hosts:", active_hosts)

banner()
print("\nExample: if your IP is 192.168.1.5")
print("Enter: 192.168.1.")
network = input("\nEnter your network (example: 192.168.1.): ")
scan_network(network)
