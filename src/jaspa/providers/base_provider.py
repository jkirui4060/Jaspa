"""
Base Provider Interface

Every AI provider integrated into Jaspa must inherit from this class.
"""

from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """Abstract base class for all AI providers."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Return the provider name."""
        pass

    @abstractmethod
    def generate(self, prompt: str) -> str:
        """
        Generate a response from the provider.

        Args:
            prompt: User or system prompt.

        Returns:
            Generated response.
        """
        pass

    @abstractmethod
    def health_check(self) -> bool:
        """
        Return True if the provider is available.
        """
        pass
