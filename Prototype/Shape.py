from abc import ABC, abstractmethod

class Shape(ABC):
    def __init__(self, source=None):
        if source:
            self.x=source.x
            self.y=source.y
            self.color=source.color

    @abstractmethod
    def clone(self):
        pass
