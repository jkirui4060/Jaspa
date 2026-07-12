import logging

from jaspa.core.state import LifecycleState

from jaspa.capability.chat import ChatCapability
from jaspa.capability.terminal import TerminalCapability
from jaspa.capability.git import GitCapability
from jaspa.capability.web import WebCapability
from jaspa.capability.document import DocumentCapability
from jaspa.capability.memory import MemoryCapability
from jaspa.capability.planning import PlanningCapability


class AppController:

    def __init__(self):
        self._state = LifecycleState.BOOTING
        self._subsystems = {}
        self.logger = logging.getLogger("JaspaController")
        self.logger.setLevel(logging.INFO)

    def initialize(self, config=None, dispatcher=None, memory=None, registry=None):
        try:
            self.logger.info("INITIALIZING SYSTEM")

            self._subsystems["config"] = config
            self._subsystems["dispatcher"] = dispatcher
            self._subsystems["memory"] = memory
            self._subsystems["registry"] = registry

            if registry is not None:
                registry.register(ChatCapability())
                registry.register(TerminalCapability())
                registry.register(GitCapability())
                registry.register(WebCapability())
                registry.register(DocumentCapability())
                registry.register(MemoryCapability())
                registry.register(PlanningCapability())

            self._state = LifecycleState.READY
            self.logger.info("SYSTEM READY")

        except Exception as e:
            self._state = LifecycleState.ERROR
            self.logger.error(f"Initialization failed: {e}")
            raise

    def start(self):
        if self._state != LifecycleState.READY:
            raise RuntimeError(f"Cannot start from state {self._state}")

        self._state = LifecycleState.OPERATIONAL
        self.logger.info("SYSTEM OPERATIONAL")

    def stop(self):
        self._state = LifecycleState.DRAINING
        self.logger.info("SYSTEM DRAINING")

        self._state = LifecycleState.TERMINATED
        self.logger.info("SYSTEM TERMINATED")

    def health(self):
        return {
            "state": self._state.name,
            "subsystems": {
                k: (v is not None)
                for k, v in self._subsystems.items()
            }
        }

    def state(self):
        return self._state.name
