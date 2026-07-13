import platform
import socket

from jaspa import __version__
from jaspa.agents.base import Agent


class LocalAgent(Agent):

    def __init__(self, registry):
        self.registry = registry

    @property
    def name(self):
        return "Local Agent"

    @property
    def hostname(self):
        return socket.gethostname()

    @property
    def os(self):
        return platform.system()

    @property
    def version(self):
        return __version__

    @property
    def capabilities(self):
        return self.registry.list()

    def health(self):
        return "ONLINE"

