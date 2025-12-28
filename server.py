import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 9001))
server.listen(1)

print("Server ready, waiting for connection...")

conn, addr = server.accept()
print("Connected from:", addr)

message = conn.recv(1024).decode()
print("Client message:", message)

conn.send("Demo received successfully".encode())

conn.close()
server.close()
