import socket

# Create a UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind the socket to a host and port
server_host = '127.0.0.1'  # localhost
server_port = 12345        # Choose an available port
server_socket.bind((server_host, server_port))

print("UDP server is running...")

# Receive and handle incoming messages
while True:
    data, client_address = server_socket.recvfrom(1024)  # Buffer size is 1024 bytes
    print(f"Received message from {client_address}: {data.decode()}")