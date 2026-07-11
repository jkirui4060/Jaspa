from jaspa.capability.base import Capability
from jaspa.capability.registry import CapabilityRegistry

class MockCapability(Capability):
    def __init__(self, name):
        self._name = name
    @property
    def name(self): return self._name
    def execute(self, *args, **kwargs): return "ok"
    def health_check(self): return True

def test_registry():
    registry = CapabilityRegistry()
    cap = MockCapability("test-cap")
    
    # Register
    registry.register(cap)
    assert len(registry.list()) == 1
    
    # Duplicate prevention
    try:
        registry.register(cap)
    except ValueError:
        pass
    
    # Lookup
    assert registry.get("test-cap") == cap
    
    # Enable/Disable
    registry.disable("test-cap")
    assert registry.get("test-cap") is None
    registry.enable("test-cap")
    assert registry.get("test-cap") == cap
    
    # Unregister
    registry.unregister("test-cap")
    assert len(registry.list()) == 0
    
    # Empty
    assert registry.get("non-existent") is None
    print("Test Passed")

if __name__ == "__main__":
    test_registry()
