import socket
domain=input ("Enter domain name:" )
ip=socket.gethostbyname(domain)
print("IP Adderss of",domain, "is",ip)
