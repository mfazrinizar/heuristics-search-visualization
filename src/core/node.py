from dataclasses import dataclass
from typing import Tuple, Optional


@dataclass
class Node:
    name: str
    x: float
    y: float
    
    def __hash__(self):
        return hash(self.name)
    
    def __eq__(self, other):
        if isinstance(other, Node):
            return self.name == other.name
        return False
    
    def __lt__(self, other):
        return self.name < other.name
    
    @property
    def position(self) -> Tuple[float, float]:
        return (self.x, self.y)
    
    def distance_to(self, other: 'Node') -> float:
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5
