import sys
import os
# Ensure root is in path for legacy routing
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from routing.provider_router import ProviderRouter

class ProviderAdapter:
    def __init__(self):
        self._router = ProviderRouter()

    def execute(self, prompt: str):
        provider = self._router.get_provider()
        if not provider:
            return {"status": "error", "message": "No primary provider configured"}
        try:
            return {"status": "success", "data": f"Prompt processed by {provider}"}
        except Exception as e:
            return {"status": "error", "message": str(e)}

    def health(self) -> bool:
        return self._router.get_provider() is not None

    def available_providers(self):
        return self._router.list_providers()
