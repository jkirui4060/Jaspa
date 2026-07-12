from jaspa.capability.base import Capability


class MemoryCapability(Capability):

    @property
    def name(self):
        return "memory"

    def execute(self, *args, **kwargs):
        return "Memory capability executed."

    def health_check(self):
        return True
