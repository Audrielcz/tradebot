from abc import ABC, abstractmethod

class Strategy(ABC):

    @abstractmethod
    def generate_signal(self, symbol, data):
        pass

    @abstractmethod
    def should_exit(self, position, data):
        pass
