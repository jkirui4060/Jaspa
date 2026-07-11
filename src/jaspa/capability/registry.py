class CapabilityRegistry:
    def __init__(self):
        self._registry = {}
        self._enabled = {}

    def register(self, capability):
        name = capability.name
        if name in self._registry:
            raise ValueError(f"Capability '{name}' already registered.")
        self._registry[name] = capability
        self._enabled[name] = True

    def unregister(self, name):
        if name in self._registry:
            del self._registry[name]
            del self._enabled[name]

    def get(self, name):
        if self._enabled.get(name, False):
            return self._registry.get(name)
        return None

    def list(self):
        return [{"name": name, "enabled": self._enabled[name]} for name in self._registry]

    def enable(self, name):
        if name in self._registry:
            self._enabled[name] = True

    def disable(self, name):
        if name in self._registry:
            self._enabled[name] = False
