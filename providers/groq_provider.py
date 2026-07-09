"""
Groq Provider
Milestone 4 - Sprint 2
"""

import os

from dotenv import load_dotenv
from groq import Groq

from providers.base_provider import BaseProvider


class GroqProvider(BaseProvider):

    def __init__(self):

        load_dotenv(os.path.expanduser("~/.config/jaspa/.env"))

        self.client = Groq(
            api_key=os.getenv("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")
        )

        self.model = "llama-3.3-70b-versatile"

    @property
    def name(self) -> str:
        return "groq"

    def health_check(self) -> bool:
        return self.client is not None

    def generate(self, prompt: str) -> str:

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content
