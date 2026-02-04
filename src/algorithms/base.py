from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Generator, Tuple
from src.core import Graph


@dataclass
class NodeInfo:
    name: str
    g: float
    h: float
    f: float
    parent: Optional[str] = None


@dataclass
class SearchState:
    step: int
    current_node: Optional[str]
    open_list: List[NodeInfo]
    closed_list: List[str]
    g_scores: Dict[str, float]
    h_scores: Dict[str, float]
    f_scores: Dict[str, float]
    parent_map: Dict[str, Optional[str]]
    path: List[str]
    path_cost: float
    is_complete: bool
    found_goal: bool
    message: str


class SearchAlgorithm(ABC):
    def __init__(self, graph: Graph, start: str, goal: str, heuristic_type: str = "euclidean"):
        self.graph = graph
        self.start = start
        self.goal = goal
        self.heuristic_type = heuristic_type
    
    @property
    @abstractmethod
    def name(self) -> str:
        pass
    
    @abstractmethod
    def search(self) -> Generator[SearchState, None, None]:
        pass
    
    def reconstruct_path(self, parent_map: Dict[str, Optional[str]], current: str) -> Tuple[List[str], float]:
        path = [current]
        total_cost = 0.0
        while parent_map.get(current) is not None:
            parent = parent_map[current]
            edge_cost = self.graph.get_edge_weight(parent, current)
            if edge_cost:
                total_cost += edge_cost
            current = parent
            path.append(current)
        path.reverse()
        return path, total_cost
    
    def get_open_list_info(self, open_set: List[Tuple[float, str]], 
                           g_scores: Dict[str, float],
                           h_scores: Dict[str, float],
                           f_scores: Dict[str, float],
                           parent_map: Dict[str, Optional[str]]) -> List[NodeInfo]:
        result = []
        for _, node_name in open_set:
            result.append(NodeInfo(
                name=node_name,
                g=g_scores.get(node_name, float('inf')),
                h=h_scores.get(node_name, 0),
                f=f_scores.get(node_name, float('inf')),
                parent=parent_map.get(node_name)
            ))
        return sorted(result, key=lambda x: x.f)
