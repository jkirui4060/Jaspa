import os

from dotenv import load_dotenv
from openai import OpenAI

from jaspa.providers.base_provider import BaseProvider


class OpenRouterProvider(BaseProvider):

    def __init__(self):

        load_dotenv(os.path.expanduser("~/.config/jaspa/.env"))

        self.client = OpenAI(
            api_key=os.getenv("OPENROUTER_API_KEY"),
            base_url="https://openrouter.ai/api/v1"
        )

        self.model = "google/gemma-3-27b-it"

    @property
    def name(self):
        return "openrouter"

    def health_check(self):
        return self.client is not None

    def generate(self, prompt):

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content
