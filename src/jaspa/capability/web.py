from jaspa.capability.base import Capability


class WebCapability(Capability):

    @property
    def name(self):
        return "web"

    def execute(self, *args, **kwargs):
        return "Web capability executed."

    def health_check(self):
        return True
