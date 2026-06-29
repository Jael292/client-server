import socket

HOST = '127.0.0.1'
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

print("Server is running...")
print(f"Listening on {HOST}:{PORT}")

conn, addr = server.accept()
print("Connected by:", addr)

while True:
    message = conn.recv(1024).decode()

    if not message:
        break

    print("Client:", message)

    if message.lower() == "bye":
        conn.send("Goodbye Client!".encode())
        break

    reply = input("Server Reply: ")
    conn.send(reply.encode())

conn.close()
server.close()