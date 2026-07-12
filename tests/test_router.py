"""
Provider Router Tests
Milestone 4 - Sprint 1
"""

from jaspa.routing.provider_router import ProviderRouter


def main():
    router = ProviderRouter()

    print("=" * 50)
    print("Jaspa Provider Router Test")
    print("=" * 50)

    provider = router.get_provider()

    if provider is None:
        print("FAILED: No provider returned.")
        return

    print(f"Registered Providers : {router.list_providers()}")
    print(f"Primary Provider     : {provider.name}")
    print(f"Health Check         : {provider.health_check()}")

    print("=" * 50)
    print("Provider Router Test PASSED")
    print("=" * 50)


if __name__ == "__main__":
    main()
