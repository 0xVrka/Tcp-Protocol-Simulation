import socket

# Create a UDP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)


client_port = 54321  # Change this to the port you want to use on the client side
# Bind the client socket to the specified port
client_socket.bind(('0.0.0.0', client_port))

server_host = '127.0.0.1'  # Server's IP address or hostname
server_port = 12345        # Server's port number

while True:
    message = input("Enter message to send: ")

    # Send data to the server
    client_socket.sendto(message.encode(), (server_host, server_port))

    # Optionally, receive a response from the server
    # response, server_address = client_socket.recvfrom(1024)
    # print(f"Received response from server: {response.decode()}")

# Close the socket when done
client_socket.close()
