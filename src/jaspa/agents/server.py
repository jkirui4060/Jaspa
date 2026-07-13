import json
import socket
import threading

from jaspa.agents.local_agent import LocalAgent
from jaspa.capability.registry import CapabilityRegistry


class AgentServer:

    def __init__(self, host="0.0.0.0", port=9500):

        self.host = host
        self.port = port
        self.running = False

        registry = CapabilityRegistry()
        self.agent = LocalAgent(registry)

    def handle_client(self, conn, addr):

        try:

            data = conn.recv(4096).decode().strip()

            if data == "HELLO":

                response = {
                    "hostname": self.agent.hostname,
                    "name": self.agent.name,
                    "os": self.agent.os,
                    "version": self.agent.version,
                    "health": self.agent.health(),
                    "capabilities": self.agent.capabilities
                }

                conn.sendall(
                    json.dumps(response).encode()
                )

        finally:

            conn.close()

    def start(self):

        self.running = True

        server = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        server.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_REUSEADDR,
            1
        )

        server.bind((self.host, self.port))
        server.listen()

        print(
            f"Agent Server listening on {self.host}:{self.port}"
        )

        while self.running:

            conn, addr = server.accept()

            threading.Thread(
                target=self.handle_client,
                args=(conn, addr),
                daemon=True
            ).start()

    def stop(self):

        self.running = False

    def status(self):

        return {
            "running": self.running
        }
