from jaspa.routing.provider_router import ProviderRouter


class ProviderAdapter:

    def __init__(self):
        self._router = ProviderRouter()


    def execute(self, prompt: str):

        provider = self._router.get_provider()

        if not provider:
            return {
                "status": "error",
                "message": "No provider available"
            }

        try:

            response = provider.generate(prompt)

            return {
                "status": "success",
                "capability": "chat",
                "provider": provider.name,
                "data": response
            }

        except Exception as e:

            return {
                "status": "error",
                "message": str(e)
            }


    def health(self):

        provider = self._router.get_provider()

        if provider:
            return provider.health_check()

        return False


    def available_providers(self):

        return self._router.list_providers()
