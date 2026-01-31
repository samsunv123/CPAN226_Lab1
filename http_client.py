# Student Name: Samsun Verma
# Student ID: CPAN226123
# Lab 1: Python Socket HTTP Client
# This script connects to gaia.cs.umass.edu using TCP over SSL (HTTPS)
# Sends a manual HTTP GET request and prints the response.

import ssl
from socket import *

server_name = 'gaia.cs.umass.edu'
server_port = 443  # HTTPS port

# 1. Create a TCP socket (IPv4, TCP)
client_socket = socket(AF_INET, SOCK_STREAM)

# 2. Create an SSL context for secure communication
context = ssl.create_default_context()

# 3. Wrap the socket with SSL
ssl_socket = context.wrap_socket(client_socket, server_hostname=server_name)

# 4. Connect to the server
ssl_socket.connect((server_name, server_port))

# 5. Prepare the HTTP GET request (manual browser simulation)
request = "GET /kurose_ross/interactive/index.php HTTP/1.1\r\nHost: gaia.cs.umass.edu\r\n\r\n"

# 6. Send the request (encoded to bytes)
ssl_socket.send(request.encode())

# 7. Receive the response (first 4096 bytes)
response = ssl_socket.recv(4096)

# 8. Decode and print the server response
print(response.decode())

# 9. Close the SSL connection
ssl_socket.close()
