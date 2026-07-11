from jaspa.providers.adapter import ProviderAdapter

def test_adapter():
    adapter = ProviderAdapter()
    
    # Test availability
    providers = adapter.available_providers()
    print(f"Available providers: {providers}")
    
    # Test health
    health = adapter.health()
    print(f"Health: {health}")
    
    # Test execution
    result = adapter.execute("test prompt")
    print(f"Execution result: {result}")
    
    assert "status" in result
    print("Test Passed")

if __name__ == "__main__":
    test_adapter()
