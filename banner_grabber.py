#!/usr/bin/env python3
# Robot Tech Solutions - Banner Grabber
# Built by Olan Tony

import socket

def banner():
    print("=" * 45)
    print("   ROBOT TECH SOLUTIONS - BANNER GRABBER")
    print("   Built by Olan Tony")
    print("=" * 45)

def grab_banner(ip, port):
    try:
        sock = socket.socket()
        sock.settimeout(3)
        sock.connect((ip, port))
        
        # Send a request
        sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
        
        # Receive response
        banner = sock.recv(1024)
        print("\n[+] Banner from", ip, "port", port)
        print("-" * 45)
        print(banner.decode(errors="ignore"))
        print("-" * 45)
        sock.close()
        
    except Exception as e:
        print("[-] Could not grab banner:", str(e))

banner()
ip = input("\nEnter IP address: ")
port = int(input("Enter port number: "))
grab_banner(ip, port)

