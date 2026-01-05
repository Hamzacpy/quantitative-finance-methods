from dataclasses import dataclass
from abc import ABC, abstractmethod

# ABC = Abstract Base Class, une classe qui ne peut pas être instanciée directement

class Payoff(ABC):
    @abstractmethod
    def __call__(self, spot: float) -> float:
        pass

@dataclass(frozen=True)
class Call(Payoff):

    strike : float
    def __call__(self, spot : float) -> float:
        return max(spot - self.strike, 0.0)
    
@dataclass(frozen=True)
class Put(Payoff):

    strike : float
    def __call__(self, spot : float) -> float:
        return max(self.strike - spot , 0.0)
        