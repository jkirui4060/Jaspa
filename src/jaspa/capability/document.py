from jaspa.capability.base import Capability


class DocumentCapability(Capability):

    @property
    def name(self):
        return "document"

    def execute(self, *args, **kwargs):
        return "Document capability executed."

    def health_check(self):
        return True

