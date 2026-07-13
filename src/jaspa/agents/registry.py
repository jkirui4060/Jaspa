class AgentRegistry:

    def __init__(self):
        self._agents = {}

    def register(self, agent):

        self._agents[agent.hostname] = agent

    def unregister(self, hostname):

        self._agents.pop(hostname, None)

    def get(self, hostname):

        return self._agents.get(hostname)

    def exists(self, hostname):

        return hostname in self._agents

    def list(self):

        return list(self._agents.values())

    def count(self):

        return len(self._agents)

    def health(self):

        return {
            hostname: agent.health()
            for hostname, agent in self._agents.items()
        }
