from jaspa.capability.base import Capability


class GitCapability(Capability):

    @property
    def name(self):
        return "git"

    def execute(self, *args, **kwargs):
        return "Git capability executed."

    def health_check(self):
        return True
