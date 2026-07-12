from jaspa.capability.base import Capability


class PlanningCapability(Capability):

    @property
    def name(self):
        return "planning"

    def execute(self, *args, **kwargs):
        return "Planning capability executed."

    def health_check(self):
        return True
