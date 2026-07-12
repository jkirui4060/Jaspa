"""
Groq Provider
Milestone 4 - Sprint 2
"""

import os

from dotenv import load_dotenv
from groq import Groq

from jaspa.providers.base_provider import BaseProvider


class GroqProvider(BaseProvider):

    def __init__(self):

        load_dotenv(os.path.expanduser("~/.config/jaspa/.env"))

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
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
