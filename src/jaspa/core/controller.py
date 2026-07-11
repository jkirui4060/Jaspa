import logging
from jaspa.core.state import LifecycleState

class AppController:
    def __init__(self):
        self._state = LifecycleState.BOOTING
        self._subsystems = {}
        self.logger = logging.getLogger("JaspaController")
        self.logger.setLevel(logging.INFO)

    def initialize(self, config=None, dispatcher=None, memory=None, registry=None):
        try:
            self.logger.info("INITIALIZING SYSTEM")
            self._subsystems['config'] = config
            self._subsystems['dispatcher'] = dispatcher
            self._subsystems['memory'] = memory
            self._subsystems['registry'] = registry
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

    def health(self) -> dict:
        return {
            "state": self._state.name,
            "subsystems": {k: (v is not None) for k, v in self._subsystems.items()}
        }

    def state(self) -> str:
        return self._state.name
