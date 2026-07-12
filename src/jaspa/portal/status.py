class PortalStatus:

    def __init__(self, controller=None, registry=None, adapter=None):
        self.controller = controller
        self.registry = registry
        self.adapter = adapter


    def snapshot(self):

        return {
            "system": {
                "state": self.controller.state()
                if self.controller else "UNKNOWN"
            },

            "capabilities": self.registry.list()
            if self.registry else [],

            "providers": {
                "available": self.adapter.available_providers()
                if self.adapter else []
            }
        }
