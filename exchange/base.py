from abc import ABC, abstractmethod

class Exchange(ABC):

    @abstractmethod
    def get_klines(self, symbol, interval, limit=500):
        pass

    @abstractmethod
    def get_balance(self, asset: str):
        pass

    @abstractmethod
    def place_order(self, symbol, side, quantity, order_type="MARKET"):
        pass

    @abstractmethod
    def get_open_positions(self):
        pass
