from jaspa.routing.provider_router import ProviderRouter

router = ProviderRouter()

provider = router.get_provider()

print("=" * 50)
print("Selected Provider :", provider.name)
print("=" * 50)

response = provider.generate(
    "Reply with exactly: Jaspa is now using OpenRouter."
)

print(response)
