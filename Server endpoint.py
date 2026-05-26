import socket
import threading

HOST = '127.0.0.1'
endpoints = {
    1: 1000,
    2: 1001,
    3: 1002
}

def handle_client(client_socket, endpoint_number):
    try:
        message = client_socket.recv(1024).decode()
        print(f"Endpoint {endpoint_number} Primljeno: {message}")
        response = f"Dobijena poruka od endpoint: {endpoint_number}"
        client_socket.send(response.encode())

    except Exception as e:
        print(f"Greska: {e}")
    finally:
        client_socket.close()

def start_endpoint(endpoint_number, port):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.bind((HOST, port))
    server.listen(5)

    print(f"Endpoint {endpoint_number} slusa na portu {port}")
    while True:
        client_socket, address = server.accept()

        print(f"Povezan klijent {address} na endpoint {endpoint_number}")

        client_thread = threading.Thread(
            target=handle_client,
            args=(client_socket, endpoint_number)
        )
        client_thread.start()


for endpoint_number, port in endpoints.items():
    thread = threading.Thread(
        target=start_endpoint,
        args=(endpoint_number, port)
    )
    thread.start()