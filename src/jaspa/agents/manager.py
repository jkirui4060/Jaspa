from jaspa.agents.local_agent import LocalAgent
from jaspa.agents.registry import AgentRegistry

from jaspa.capability.registry import CapabilityRegistry
from jaspa.core.controller import AppController


class AgentManager:

    def __init__(self):

        self.registry = AgentRegistry()

        capability_registry = CapabilityRegistry()

        controller = AppController()

        controller.initialize(registry=capability_registry)

        self.local_agent = LocalAgent(capability_registry)

        self.registry.register(self.local_agent)

    def local(self):

        return self.local_agent

    def register(self, agent):

        self.registry.register(agent)

    def unregister(self, hostname):

        self.registry.unregister(hostname)

    def get(self, hostname):

        return self.registry.get(hostname)

    def agents(self):

        return self.registry.list()

    def count(self):

        return self.registry.count()

    def health(self):

        return self.registry.health()
