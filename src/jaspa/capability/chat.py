from jaspa.capability.base import Capability
from jaspa.providers.adapter import ProviderAdapter


class ChatCapability(Capability):

    def __init__(self):
        self.adapter = ProviderAdapter()

    @property
    def name(self) -> str:
        return "chat"

    def execute(self, prompt: str):
        return self.adapter.execute(prompt)

    def health_check(self) -> bool:
        return self.adapter.health()
