from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay():
        pass