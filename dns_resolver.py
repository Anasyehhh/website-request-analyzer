import socket

import socket
import time

hostname = input("Enter hostname: ")

start = time.perf_counter()

ip = socket.gethostbyname(hostname,443)

end = time.perf_counter()

dns_time = (end - start) * 1000

print("IP Address:", ip)
print("Resolution Time:", round(dns_time, 2), "ms")