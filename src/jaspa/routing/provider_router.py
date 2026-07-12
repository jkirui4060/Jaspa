from jaspa.routing.config_loader import ConfigLoader
from jaspa.providers.gemini_provider import GeminiProvider
from jaspa.providers.groq_provider import GroqProvider
from jaspa.providers.openrouter_provider import OpenRouterProvider


class ProviderRouter:

    def __init__(self):
        self.config = ConfigLoader()
        self.providers = {}
        self._register()

    def _register(self):
        try:
            self.providers["gemini"] = GeminiProvider()
        except Exception as e:
            print(f"Failed to register Gemini: {e}")

        try:
            self.providers["groq"] = GroqProvider()
        except Exception as e:
            print(f"Failed to register Groq: {e}")

        try:
            self.providers["openrouter"] = OpenRouterProvider()
        except Exception as e:
            print(f"Failed to register OpenRouter: {e}")

    def get_provider(self, name=None):
        if name:
            return self.providers.get(name)

        primary = self.config.get_primary_reasoning_provider()

        if primary == "auto":
            if "groq" in self.providers:
                return self.providers["groq"]
            elif self.providers:
                return next(iter(self.providers.values()))
            return None

        return self.providers.get(primary)

    def list_providers(self):
        return list(self.providers.keys())
