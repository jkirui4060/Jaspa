from routing.config_loader import ConfigLoader
from providers.gemini_provider import GeminiProvider
from providers.groq_provider import GroqProvider
from providers.openrouter_provider import OpenRouterProvider


class ProviderRouter:

    def __init__(self):

        self.providers = {}

        self.config = ConfigLoader()

        self._register()

    def _register(self):

        primary = self.config.get_primary_reasoning_provider()

        if primary == "gemini":
            self.providers["gemini"] = GeminiProvider()

        elif primary == "groq":
            self.providers["groq"] = GroqProvider()

        elif primary == "openrouter":
            self.providers["openrouter"] = OpenRouterProvider()

    def get_provider(self):

        primary = self.config.get_primary_reasoning_provider()

        return self.providers.get(primary)

    def list_providers(self):

        return list(self.providers.keys())
