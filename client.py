import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print("Client trying to connect...")
client.connect(("127.0.0.1", 9001))

client.send("Hello! This is just a demo connection.".encode())

response = client.recv(1024).decode()
print("Server replied:", response)

client.close()
