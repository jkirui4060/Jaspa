from abc import ABC, abstractmethod

class Capability(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def execute(self, *args, **kwargs):
        pass

    @abstractmethod
    def health_check(self) -> bool:
        pass
