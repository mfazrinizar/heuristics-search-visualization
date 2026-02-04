from src.core import Graph


def create_simple_graph() -> tuple:
    graph = Graph()
    
    graph.add_node("A", 0, 0)
    graph.add_node("B", 1, 2)
    graph.add_node("C", 2, 0)
    graph.add_node("D", 3, 2)
    graph.add_node("E", 4, 1)
    
    graph.add_edge("A", "B", 3)
    graph.add_edge("A", "C", 4)
    graph.add_edge("B", "C", 1)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 2)
    graph.add_edge("C", "E", 6)
    graph.add_edge("D", "E", 1)
    
    return graph, "A", "E", "Simple 5-Node Graph"
