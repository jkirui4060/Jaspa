from abc import ABC, abstractmethod


class Agent(ABC):

    @property
    @abstractmethod
    def name(self):
        pass

    @property
    @abstractmethod
    def hostname(self):
        pass

    @property
    @abstractmethod
    def os(self):
        pass

    @property
    @abstractmethod
    def version(self):
        pass

    @property
    @abstractmethod
    def capabilities(self):
        pass

    @abstractmethod
    def health(self):
        pass
