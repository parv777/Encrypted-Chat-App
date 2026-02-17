from crypto.aes_cipher import decrypt_message
from utils.logger import log_message

def handle_client(client_socket, clients):
    while True:
        try:
            data = client_socket.recv(4096)
            if not data:
                break

            message = decrypt_message(data)
            print("Client:", message)

            log_message("logs/chat_history.txt", message)

            # broadcast to others
            for c in clients:
                if c != client_socket:
                    c.send(data)

        except:
            break

    client_socket.close()
    clients.remove(client_socket)
