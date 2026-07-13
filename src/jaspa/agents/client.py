import json
import socket


class AgentClient:

    def __init__(self, host="127.0.0.1", port=9500):
        self.host = host
        self.port = port

    def hello(self):

        with socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        ) as client:

            client.connect((self.host, self.port))

            client.sendall(b"HELLO")

            response = client.recv(8192)

            return json.loads(response.decode())
