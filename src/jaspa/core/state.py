from enum import Enum, auto

class LifecycleState(Enum):
    BOOTING = auto()
    READY = auto()
    OPERATIONAL = auto()
    DRAINING = auto()
    TERMINATED = auto()
    ERROR = auto()
