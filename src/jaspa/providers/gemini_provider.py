"""
Gemini Provider
Milestone 4 - Sprint 1

Initial implementation.
"""

from jaspa.providers.base_provider import BaseProvider


class GeminiProvider(BaseProvider):

    @property
    def name(self):
        return "gemini"

    def generate(self, prompt: str) -> str:
        raise NotImplementedError(
            "Gemini integration will be implemented in Sprint 1."
        )

    def health_check(self) -> bool:
        return True
