import socket

# Get your own hostname
hostname = socket.gethostname()
print("[+] Your hostname:", hostname)

# Get your own IP
my_ip = socket.gethostbyname(hostname)
print("[+] Your IP:", my_ip)

# Look up any website IP
google_ip = socket.gethostbyname("google.com")
print("[+] Google IP:", google_ip)

facebook_ip = socket.gethostbyname("facebook.com")
print("[+] Facebook IP:", facebook_ip)

