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
    
    def euclidean_distance_to(self, other: 'Node') -> float:
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5
    
    def manhattan_distance_to(self, other: 'Node') -> float:
        return abs(self.x - other.x) + abs(self.y - other.y)
    
    def distance_to(self, other: 'Node', heuristic_type: str = "euclidean") -> float:
        if heuristic_type == "manhattan":
            return self.manhattan_distance_to(other)
        return self.euclidean_distance_to(other)
