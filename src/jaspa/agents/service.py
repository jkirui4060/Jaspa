from jaspa.agents.server import AgentServer


class AgentService:

    def __init__(self):

        self.server = AgentServer()

    def start(self):

        self.server.start()

    def stop(self):

        self.server.stop()

    def status(self):

        return self.server.status()
