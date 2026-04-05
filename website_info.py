#!/usr/bin/env python3
# Robot Tech Solutions - Website Info Tool
# Built by Olan Tony

import socket
import requests

def banner():
    print("=" * 45)
    print("  ROBOT TECH SOLUTIONS - WEBSITE INFO")
    print("  Built by Olan Tony")
    print("=" * 45)

def get_website_info(url):
    print("\n[*] Gathering info for:", url)
    print("-" * 45)
    
    try:
        # Get IP address
        domain = url.replace("https://","").replace("http://","")
        ip = socket.gethostbyname(domain)
        print("[+] IP Address:", ip)
        
        # Get HTTP headers
        response = requests.get("http://" + domain, timeout=5)
        headers = response.headers
        
        print("[+] Status Code:", response.status_code)
        
        if "Server" in headers:
            print("[+] Server:", headers["Server"])
            
        if "Content-Type" in headers:
            print("[+] Content Type:", headers["Content-Type"])
            
        if "X-Powered-By" in headers:
            print("[+] Powered By:", headers["X-Powered-By"])
            
        print("[+] Response Time:", response.elapsed.total_seconds(), "seconds")
        
    except Exception as e:
        print("[-] Error:", str(e))
    
    print("-" * 45)
    print("[*] Done!")
banner()
url = input("\nEnter website (example: google.com): ")
get_website_info(url)
