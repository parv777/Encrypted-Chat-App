import socket
import threading
from config.settings import HOST, PORT
from server.client_handler import handle_client

clients = []

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[SERVER STARTED] {HOST}:{PORT}")

    while True:
        client_socket, addr = server.accept()
        print("Connected:", addr)

        clients.append(client_socket)

        thread = threading.Thread(
            target=handle_client,
            args=(client_socket, clients)
        )
        thread.start()
