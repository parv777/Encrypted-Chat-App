import socket
import threading
from crypto.aes_cipher import encrypt_message, decrypt_message
from config.settings import HOST, PORT

def receive_messages(sock):
    while True:
        try:
            data = sock.recv(4096)
            if data:
                message = decrypt_message(data)
                print("\nFriend:", message)
        except:
            break

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    threading.Thread(target=receive_messages, args=(client,), daemon=True).start()

    while True:
        msg = input("You: ")
        encrypted = encrypt_message(msg)
        client.send(encrypted)
