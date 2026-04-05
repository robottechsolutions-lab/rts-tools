#!/usr/bin/env python3
# Robot Tech Solutions - Port Scanner
# Built by Olan Tony

import socket
from datetime import datetime

def banner():
    print("=" * 45)
    print("    ROBOT TECH SOLUTIONS - PORT SCANNER")
    print("    Built by Olan Tony")
    print("=" * 45)

def scan_ports(target, start_port, end_port):
    print("\n[*] Target:", target)
    print("[*] Scanning ports", start_port, "to", end_port)
    print("[*] Started at:", datetime.now())
    print("-" * 45)
    
    open_ports = []
    
    for port in range(start_port, end_port + 1):
        try:
            # Create socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.5)
            
            # Try to connect to port
            result = sock.connect_ex((target, port))
            
            if result == 0:
                print("[+] Port", port, "is OPEN")
                open_ports.append(port)
            
            sock.close()
            
        except Exception as e:
            pass
    
    print("-" * 45)
    print("[*] Scan complete!")
    print("[*] Open ports found:", len(open_ports))
    if open_ports:
        print("[*] Open ports:", open_ports)

# Run the scanner
banner()
target = input("\nEnter target IP or website: ")
start = int(input("Enter start port: "))
end = int(input("Enter end port: "))
scan_ports(target, start, end)
