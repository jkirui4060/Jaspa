from routing.config_loader import ConfigLoader

from providers.gemini_provider import GeminiProvider
from providers.groq_provider import GroqProvider
from providers.openrouter_provider import OpenRouterProvider


class ProviderRouter:

    def __init__(self):

        self.config = ConfigLoader()

        self.providers = {}

        self._register()

    def _register(self):

        self.providers["gemini"] = GeminiProvider()

        self.providers["groq"] = GroqProvider()

        self.providers["openrouter"] = OpenRouterProvider()

    def get_provider(self):

        primary = self.config.get_primary_reasoning_provider()

        return self.providers.get(primary)

    def choose_provider(self, task: str):

        routing = self.config.config.get("routing", {})

        provider_name = routing.get(task)

        if provider_name is None:
            provider_name = self.config.get_primary_reasoning_provider()

        return self.providers.get(provider_name)

    def list_providers(self):

        return list(self.providers.keys())
