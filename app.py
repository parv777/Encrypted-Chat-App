from server.server import start_server
from client.client import start_client

mode = input("Enter mode (server/client): ")

if mode == "server":
    start_server()
elif mode == "client":
    start_client()
