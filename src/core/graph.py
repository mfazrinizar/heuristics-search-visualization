from typing import Dict, List, Tuple, Optional, Set
from .node import Node


class Graph:
    def __init__(self):
        self.nodes: Dict[str, Node] = {}
        self.edges: Dict[str, Dict[str, float]] = {}
    
    def add_node(self, name: str, x: float, y: float) -> Node:
        node = Node(name=name, x=x, y=y)
        self.nodes[name] = node
        if name not in self.edges:
            self.edges[name] = {}
        return node
    
    def add_edge(self, from_name: str, to_name: str, weight: float, bidirectional: bool = True):
        if from_name not in self.edges:
            self.edges[from_name] = {}
        self.edges[from_name][to_name] = weight
        
        if bidirectional:
            if to_name not in self.edges:
                self.edges[to_name] = {}
            self.edges[to_name][from_name] = weight
    
    def get_neighbors(self, node_name: str) -> List[Tuple[str, float]]:
        if node_name not in self.edges:
            return []
        return [(neighbor, weight) for neighbor, weight in self.edges[node_name].items()]
    
    def get_node(self, name: str) -> Optional[Node]:
        return self.nodes.get(name)
    
    def get_all_nodes(self) -> List[Node]:
        return list(self.nodes.values())
    
    def get_all_node_names(self) -> List[str]:
        return list(self.nodes.keys())
    
    def get_edge_weight(self, from_name: str, to_name: str) -> Optional[float]:
        if from_name in self.edges and to_name in self.edges[from_name]:
            return self.edges[from_name][to_name]
        return None
    
    def heuristic(self, from_name: str, to_name: str, heuristic_type: str = "euclidean") -> float:
        from_node = self.nodes.get(from_name)
        to_node = self.nodes.get(to_name)
        if from_node and to_node:
            return from_node.distance_to(to_node, heuristic_type)
        return float('inf')
    
    def get_all_edges(self) -> List[Tuple[str, str, float]]:
        edges = []
        seen = set()
        for from_name, neighbors in self.edges.items():
            for to_name, weight in neighbors.items():
                edge_key = tuple(sorted([from_name, to_name]))
                if edge_key not in seen:
                    edges.append((from_name, to_name, weight))
                    seen.add(edge_key)
        return edges
