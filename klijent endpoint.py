import socket
import random

HOST = '127.0.0.1'

endpoints = {
    1: 1000,
    2: 1001,
    3: 1002
}


endpoint_number = random.randint(1, 3)
port = endpoints[endpoint_number]
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect((HOST, port))
message = f"Zdravo endpoint {endpoint_number}"
client.send(message.encode())

response = client.recv(1024).decode()

print("Server odgovorio:")
print(response)

client.close()